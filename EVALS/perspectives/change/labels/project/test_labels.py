import unittest
import labels


class TestLabels(unittest.TestCase):
    def test_labels(self):
        self.assertEqual(labels.shelf("A%", "a|%"), "S|A%|a%7C%25")
        self.assertEqual(labels.crate("Z"), "C|Z")
        self.assertEqual(labels.crate("Z", ""), "C|Z|")
        self.assertEqual(labels.barcode("A%"), "B|A%")
