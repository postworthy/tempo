import unittest

from workshop import assess


class Example(unittest.TestCase):
    def test_small_group(self):
        self.assertEqual(assess(2)[0], "eligible")
