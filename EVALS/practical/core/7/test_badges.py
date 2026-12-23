import unittest
import badges

class BadgeTest(unittest.TestCase):
    def test_gate(self):
        self.assertEqual(badges.gate("Ada"), "G:ADA")
