import unittest

from relay import transfer


class RelayExample(unittest.TestCase):
    def test_move_a_bin(self):
        self.assertEqual(transfer(["L|bin+4"], "N")["sent"], ["N|bin 4"])
