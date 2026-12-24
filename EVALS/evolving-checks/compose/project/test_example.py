import unittest

from route import Turn, preview


class Example(unittest.TestCase):
    def test_roll_east(self):
        self.assertEqual(preview((1, 2), [(Turn.RIGHT, 2)]), ((3, 2), (1, 0), 0))
