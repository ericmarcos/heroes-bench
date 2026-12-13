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
