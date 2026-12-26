import unittest

from press import sheets
from finishing import staples, blank_pages
from sales import quote
from packing import fits


class Orders(unittest.TestCase):
    def test_fold(self):
        self.assertEqual(sheets("saddle", 15), 4)
        self.assertEqual(blank_pages("saddle", 15), 1)
        self.assertEqual(quote("saddle", 15), 118)
        self.assertFalse(fits("saddle", 15, 3))
        self.assertEqual(staples("saddle", 49), 3)

    def test_wire(self):
        self.assertTrue(fits("wire", 9, 5))
        self.assertEqual(quote("wire", 9), 175)

    def test_proof(self):
        self.assertEqual(quote("wire", 9, proof=True), 52)
        self.assertEqual(staples("saddle", 80, proof=True), 0)
