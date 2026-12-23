import tempfile
import unittest
from pathlib import Path
from compare import DATA, table

class Outcomes(unittest.TestCase):
    def test_pilot(self):
        self.assertEqual(table().count('<td>'), 24)
        self.assertIn('<td>112,896</td>', table())

    def test_invalid(self):
        lines = DATA.read_text().splitlines()
        for bad in [lines[:-1], lines[:-1]+lines[1:2],
                    [lines[0],lines[1].replace(',gold,',',tiles,')]+lines[2:],
                    [lines[0],lines[1].replace('true','false')]+lines[2:]]:
            with self.subTest(row=bad[1]), tempfile.TemporaryDirectory() as folder:
                path = Path(folder)/'bad.csv'
                path.write_text('\n'.join(bad))
                with self.assertRaises(ValueError):
                    table(path)

class Frontier(unittest.TestCase):
    def test_summary(self):
        from frontier import read_results, scores
        self.assertEqual([(round(s,1),round(e,1),w) for _,s,e,w in scores(read_results())],
                         [(95.7,91.3,3),(79.7,59.4,3),(67.0,67.3,2)])

    def test_missing_is_not_a_loss(self):
        from frontier import read_results, scores
        rows = read_results()
        rows[-1][-1] = ''
        with self.assertRaises(ValueError):
            scores(rows)

    def test_fixed_targets(self):
        from frontier import credit, read_results, scores
        self.assertEqual(credit('Gold held', 'higher', 150000), 1)
        self.assertEqual(credit('Capture all towns', 'lower', 5), .8)
        self.assertEqual(credit('Build a top dwelling', 'lower', 14), 1)
        rows = read_results()
        other_scores = scores(rows)[1:]
        rows[0][4], rows[1][4] = '150000', '3'
        self.assertEqual(scores(rows)[0][1], 100)
        self.assertEqual(scores(rows)[1:], other_scores)

class Transfer(unittest.TestCase):
    def test_article_matches_data(self):
        from transfer import table
        post = Path(__file__).resolve().parents[1] / 'site' / 'posts' / 'transfer.md'
        self.assertIn(table(), post.read_text(encoding='utf8'))

    def test_summary(self):
        from transfer import read_results
        results = read_results()
        self.assertEqual([round(v, 1) for v in results['vcmi', 'built_in_ai', 'broad', 'all']], [47.6, 5.7, 3.1, 8.5])
        self.assertEqual([round(results['vcmi', 'built_in_ai', 'broad', r][1], 1) for r in '123'], [9.4, 4.6, 3.1])

    def test_invalid(self):
        from transfer import DATA as path, read_results
        lines = path.read_text().splitlines()
        for bad in [lines[:-1], lines + lines[-1:], [lines[0], lines[1], lines[2].replace(',246,', ',247,')] + lines[3:]]:
            with self.subTest(rows=len(bad)), tempfile.TemporaryDirectory() as folder:
                copy = Path(folder) / 'bad.csv'
                copy.write_text('\n'.join(bad))
                with self.assertRaises(ValueError):
                    read_results(copy)
