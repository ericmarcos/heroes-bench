const repo = 'ericmarcos/vcmi-ai'
const platforms = [
  ['Mac · Apple silicon', 'macOS-arm64.dmg'],
  ['Mac · Intel', 'macOS-x64.dmg'],
  ['Windows · x64', 'Windows-x64.zip'],
  ['Linux · x64', 'Linux-x64.AppImage'],
  ['Linux · ARM64', 'Linux-arm64.AppImage'],
]

function packages(releases) {
  // A platform may sit out a release. Prefer a stable build for each one.
  const available = releases.filter(r =>
    !r.draft && r.published_at && /^ai-v\d+\.\d+\.\d+(-preview\.\d+)?$/.test(r.tag_name) &&
    r.prerelease === r.tag_name.includes('-preview.') && Array.isArray(r.assets))
    .sort((a,b) => Number(a.prerelease) - Number(b.prerelease) || b.published_at.localeCompare(a.published_at))
  const rows = document.createDocumentFragment()
  for (const [platform, file] of platforms) {
    const name = 'VCMI-AI-' + file
    const release = available.find(r => [name, 'SHA256SUMS'].every(asset =>
      r.assets.some(a => a.name === asset && a.state === 'uploaded' && a.size > 0)))
    if (!release) continue
    const base = 'https://github.com/' + repo + '/releases/download/' + release.tag_name + '/'
    const row = document.createElement('div')
    const link = document.createElement('a')
    link.href = base + name
    link.textContent = '↓  ' + platform + ' (.' + file.split('.').pop() + ')'
    const checksum = document.createElement('a')
    checksum.href = base + 'SHA256SUMS'
    checksum.textContent = 'SHA256'
    checksum.setAttribute('aria-label', platform + ' checksums')
    const version = document.createElement('span')
    version.textContent = release.tag_name.slice(3)
    row.append(link, version, checksum)
    rows.append(row)
  }
  return rows
}

async function downloads(status) {
  status.textContent = 'Checking GitHub for builds…'
  try {
    const response = await fetch('https://api.github.com/repos/' + repo + '/releases?per_page=100',
      {signal: AbortSignal.timeout(9000), credentials:'omit'})
    if (!response.ok) throw new Error('Release lookup failed')
    const rows = packages(await response.json())
    status.textContent = rows.childElementCount
      ? 'Choose your computer. Preview builds are for testing.'
      : 'No packaged builds are available yet. You can build from source or check back after the first release.'
    document.querySelector('#packages').replaceChildren(rows)
  } catch {
    status.textContent = 'Couldn’t load the download list. Check GitHub Releases directly.'
  }
}
const statusLine = document.querySelector('#status')
if (statusLine) downloads(statusLine)

const video = document.querySelector('[data-video]')
video?.addEventListener('click', event => {
  if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return
  event.preventDefault()
  const player = document.createElement('iframe')
  player.title = video.innerText.trim()
  player.src = 'https://www.youtube-nocookie.com/embed/' + video.dataset.video + '?autoplay=1'
  player.allow = 'autoplay; encrypted-media; picture-in-picture'
  player.allowFullscreen = true
  video.replaceWith(player)
  player.focus()
})

const search = document.querySelector('#filter')
if (search) {
  search.parentElement.hidden = false
  const items = [...document.querySelectorAll('#options dl > div')]
  function filterOptions() {
    const value = search.value.toLowerCase().trim()
    let count = 0
    for (const item of items) {
      item.hidden = !item.textContent.toLowerCase().includes(value)
      if (!item.hidden) count++
    }
    document.querySelector('#count').textContent = count ? count + ' entries' : 'No matches. Try “timeout”.'
  }
  search.addEventListener('input', filterOptions)
  filterOptions()
}

for (const code of document.querySelectorAll('pre code')) {
  if (!navigator.clipboard) break
  const button = document.createElement('button')
  button.type = 'button'
  button.textContent = 'Copy'
  button.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(code.textContent)
      button.textContent = 'Copied'
    } catch {
      button.textContent = 'Select text to copy'
    }
    setTimeout(() => { button.textContent = 'Copy' }, 2500)
  })
  code.after(button)
}
