import unittest
from dataclasses import replace

from preview import SAMPLE, START, STOP
from reports import BranchTotal, Posting, Statement, journal, statements, totals


class PreviewTests(unittest.TestCase):
    def test_directory(self):
        page = statements(SAMPLE, START, STOP, limit=1)
        self.assertEqual(page.rows, (Statement("south", "001", 25),))
        self.assertIsNotNone(page.cursor)
        last = statements(SAMPLE, START, STOP, limit=1, after=page.cursor)
        self.assertEqual(last.rows, (Statement("north", "102", 25),))
        self.assertIsNone(last.cursor)

    def test_journal(self):
        self.assertEqual(journal(SAMPLE, START, STOP), (
            Posting("north", "102", "0.25"),
            Posting("south", "001", "0.25"),
        ))

    def test_managers(self):
        self.assertEqual(totals(SAMPLE, START, STOP), (
            BranchTotal("north", 1, 25),
            BranchTotal("south", 1, 25),
        ))

    def test_empty(self):
        empty = replace(SAMPLE, loans=(), changes=())
        self.assertEqual(statements(empty, START, STOP).rows, ())
        self.assertEqual(journal(empty, START, STOP), ())
        self.assertEqual(totals(empty, START, STOP), ())


if __name__ == "__main__":
    unittest.main()
