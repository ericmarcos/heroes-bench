"""Minimal standard-library Markdown and frontmatter renderer for blog posts."""
from html import escape
import re

_BLOCK_HTML_TAGS = (
    'figure', 'div', 'table', 'details', 'section', 'aside',
    'blockquote', 'pre', 'ul', 'ol', 'dl', 'hr', 'iframe', 'svg',
)
_BLOCK_HTML_START = re.compile(
    r'^\s*<(' + '|'.join(_BLOCK_HTML_TAGS) + r')\b[^>]*>',
    re.IGNORECASE,
)
_FENCE_RE = re.compile(r'^(`{3,}|~{3,})([^\n]*)$')
_HEADING_RE = re.compile(r'^(#{1,6})\s+(.*?)(?:\s+#+)?\s*$')
_HR_RE = re.compile(r'^\s*(?:[-*_]\s*){3,}$')
_UL_RE = re.compile(r'^\s*[-*+]\s+(.*)$')
_OL_RE = re.compile(r'^\s*\d+\.\s+(.*)$')
_BQ_RE = re.compile(r'^\s*>\s?(.*)$')

_CODE_SPAN_RE = re.compile(r'(`+)(.+?)\1')
_ESCAPE_RE = re.compile(r'\\([\\`*_{}\[\]()#+\-.!<>])')
_INLINE_HTML_RE = re.compile(r'</?[A-Za-z][A-Za-z0-9-]*(?:\s+[^<>]*?)?/?>')
_IMAGE_RE = re.compile(r'!\[([^\]]*)\]\(([^)\s]+)(?:\s+"([^"]*)")?\)')
_LINK_RE = re.compile(r'\[([^\]]+)\]\(([^)\s]+)(?:\s+"([^"]*)")?\)')
_AMP_RE = re.compile(r'&(?!(?:#\d+|#x[0-9a-fA-F]+|[A-Za-z]+);)')
_PLACEHOLDER_RE = re.compile(r'\x00(\d+)\x00')


def parse_post(text):
    """Split optional YAML-style frontmatter from a Markdown document."""
    lines = text.replace('\r\n', '\n').replace('\r', '\n').split('\n')
    if not lines or lines[0].strip() != '---':
        return {}, text
    meta = {}
    end = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == '---':
            end = idx
            break
        line = lines[idx].strip()
        if not line or line.startswith('#'):
            continue
        if ':' not in line:
            raise ValueError(f'Invalid frontmatter line: {lines[idx]!r}')
        key, value = line.split(':', 1)
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in ('"', "'"):
            value = value[1:-1]
        meta[key.strip()] = value
    if end is None:
        raise ValueError('Unterminated frontmatter block')
    return meta, '\n'.join(lines[end + 1:]).lstrip('\n')


def _apply_emphasis(text):
    text = _AMP_RE.sub('&amp;', text).replace('<', '&lt;').replace('>', '&gt;')
    text = re.sub(r'\*\*\*(.+?)\*\*\*', r'<strong><em>\1</em></strong>', text)
    text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
    text = re.sub(r'(?<!\w)__(.+?)__(?!\w)', r'<strong>\1</strong>', text)
    text = re.sub(r'\*(.+?)\*', r'<em>\1</em>', text)
    text = re.sub(r'(?<!\w)_(.+?)_(?!\w)', r'<em>\1</em>', text)
    return text


def render_inline(text):
    """Render inline Markdown formatting to HTML."""
    tokens = []

    def stash(html):
        token = f'\x00{len(tokens)}\x00'
        tokens.append(html)
        return token

    def replace_code(match):
        code = match.group(2)
        if len(code) >= 2 and code.startswith(' ') and code.endswith(' ') and code.strip():
            code = code[1:-1]
        return stash(f'<code>{escape(code)}</code>')

    def replace_escape(match):
        return stash(escape(match.group(1)))

    def replace_image(match):
        alt = escape(match.group(1), quote=True)
        src = escape(match.group(2), quote=True)
        title = match.group(3)
        title_attr = f' title="{escape(title, quote=True)}"' if title else ''
        return stash(f'<img src="{src}" alt="{alt}"{title_attr} loading="lazy">')

    def replace_link(match):
        label = _apply_emphasis(match.group(1))
        href = escape(match.group(2), quote=True)
        title = match.group(3)
        title_attr = f' title="{escape(title, quote=True)}"' if title else ''
        return stash(f'<a href="{href}"{title_attr}>{label}</a>')

    text = _CODE_SPAN_RE.sub(replace_code, text)
    text = _ESCAPE_RE.sub(replace_escape, text)
    text = _INLINE_HTML_RE.sub(lambda m: stash(m.group(0)), text)
    text = _IMAGE_RE.sub(replace_image, text)
    text = _LINK_RE.sub(replace_link, text)
    text = _apply_emphasis(text)

    while '\x00' in text:
        text = _PLACEHOLDER_RE.sub(lambda m: tokens[int(m.group(1))], text)
    return text


def _is_block_start(line):
    return bool(
        not line.strip()
        or _FENCE_RE.match(line)
        or line.lstrip().startswith('<!--')
        or _BLOCK_HTML_START.match(line)
        or _HEADING_RE.match(line)
        or _HR_RE.match(line)
        or _BQ_RE.match(line)
        or _UL_RE.match(line)
        or _OL_RE.match(line)
    )


def render_markdown(text):
    """Render Markdown text (with passthrough raw HTML blocks) to HTML."""
    lines = text.replace('\r\n', '\n').replace('\r', '\n').split('\n')
    blocks = []
    i = 0
    n = len(lines)

    while i < n:
        line = lines[i]
        if not line.strip():
            i += 1
            continue

        # Fenced code block
        fence = _FENCE_RE.match(line)
        if fence:
            marker = fence.group(1)
            close_re = re.compile(rf'^{re.escape(marker[0])}{{{len(marker)},}}\s*$')
            i += 1
            code_lines = []
            while i < n and not close_re.match(lines[i]):
                code_lines.append(lines[i])
                i += 1
            if i < n:
                i += 1
            blocks.append(f'<pre><code>{escape(chr(10).join(code_lines))}</code></pre>')
            continue

        # Raw HTML comment block
        if line.lstrip().startswith('<!--'):
            html_lines = [line]
            i += 1
            while '-->' not in html_lines[-1] and i < n:
                html_lines.append(lines[i])
                i += 1
            blocks.append('\n'.join(html_lines))
            continue

        # Raw HTML block (e.g. <figure>...</figure>)
        html_match = _BLOCK_HTML_START.match(line)
        if html_match:
            tag = html_match.group(1).lower()
            if tag == 'hr' or line.rstrip().endswith('/>'):
                blocks.append(line)
                i += 1
                continue
            open_re = re.compile(rf'<{tag}\b[^>]*>', re.IGNORECASE)
            close_re = re.compile(rf'</{tag}\s*>', re.IGNORECASE)
            depth = len(open_re.findall(line)) - len(close_re.findall(line))
            html_lines = [line]
            i += 1
            while depth > 0 and i < n:
                depth += len(open_re.findall(lines[i])) - len(close_re.findall(lines[i]))
                html_lines.append(lines[i])
                i += 1
            blocks.append('\n'.join(html_lines))
            continue

        # Heading
        heading = _HEADING_RE.match(line)
        if heading:
            level = len(heading.group(1))
            blocks.append(f'<h{level}>{render_inline(heading.group(2))}</h{level}>')
            i += 1
            continue

        # Horizontal rule
        if _HR_RE.match(line):
            blocks.append('<hr>')
            i += 1
            continue

        # Blockquote
        if _BQ_RE.match(line):
            bq_lines = []
            while i < n:
                m = _BQ_RE.match(lines[i])
                if not m:
                    break
                bq_lines.append(m.group(1))
                i += 1
            blocks.append(f'<blockquote>\n{render_markdown(chr(10).join(bq_lines))}\n</blockquote>')
            continue

        # Unordered list
        if _UL_RE.match(line):
            items = []
            while i < n:
                m = _UL_RE.match(lines[i])
                if m:
                    items.append(m.group(1))
                    i += 1
                elif items and re.match(r'^\s{2,}\S', lines[i]):
                    items[-1] += ' ' + lines[i].strip()
                    i += 1
                else:
                    break
            lis = '\n'.join(f'<li>{render_inline(item)}</li>' for item in items)
            blocks.append(f'<ul>\n{lis}\n</ul>')
            continue

        # Ordered list
        if _OL_RE.match(line):
            items = []
            while i < n:
                m = _OL_RE.match(lines[i])
                if m:
                    items.append(m.group(1))
                    i += 1
                elif items and re.match(r'^\s{2,}\S', lines[i]):
                    items[-1] += ' ' + lines[i].strip()
                    i += 1
                else:
                    break
            lis = '\n'.join(f'<li>{render_inline(item)}</li>' for item in items)
            blocks.append(f'<ol>\n{lis}\n</ol>')
            continue

        # Paragraph
        para_lines = [line.strip()]
        i += 1
        while i < n and not _is_block_start(lines[i]):
            para_lines.append(lines[i].strip())
            i += 1
        blocks.append(f'<p>{render_inline(" ".join(para_lines))}</p>')

    return '\n'.join(blocks) + ('\n' if blocks else '')
