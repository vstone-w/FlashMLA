"""CPU contract for the logical AI-core grid used by prefill and decode."""
import unittest


class GridTest(unittest.TestCase):
    def test_exact_coverage(self):
        for cores in (28, 32):
            for splits in (1, 2):
                for rows in (1, 13, 14, 15, 16, 17, 27, 28, 29, 31, 32, 33, 65, 8193):
                    grid = min(rows * splits, cores)
                    tasks = [(row, block % splits)
                             for block in range(grid)
                             for row in range(block // splits, rows, cores // splits)]
                    expected = [(r, s) for r in range(rows) for s in range(splits)]
                    self.assertEqual(sorted(tasks), expected)


if __name__ == "__main__":
    unittest.main()
