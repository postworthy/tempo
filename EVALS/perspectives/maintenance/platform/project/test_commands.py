import unittest
import commands as c


class CommandTest(unittest.TestCase):
    def test_kiosk(self):
        self.assertEqual(c.kiosk("map A"), ["atlas", "preview", "map A", "--small"])

    def test_argv(self):
        self.assertEqual(c.publish("map A", "x y")[-3:], ["map A", "--out", "x y"])
