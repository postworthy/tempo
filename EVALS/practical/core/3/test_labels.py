import unittest
from labels import label

class Labels(unittest.TestCase):
    def test_integer(self):
        self.assertEqual(label(42), "42")
