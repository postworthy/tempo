import unittest

from ribbon import convert


class Example(unittest.TestCase):
    def test_reverse(self):
        self.assertEqual(convert(["OX|flip"]), ["XO----------"])
