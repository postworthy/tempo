import unittest
import catalog as c


class CatalogTest(unittest.TestCase):
    def test_exact(self):
        codes, rules = ["a", "A", "a"], ["a"]
        self.assertEqual(c.labels(codes, rules), ["A", "A"])
        self.assertEqual(c.tally(codes, rules), 2)
        self.assertEqual(c.rejected(codes, rules), [(1, "A")])
