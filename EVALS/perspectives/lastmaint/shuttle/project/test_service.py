import unittest

from board import calls
from driver import leg
from rides import destinations, zone
from signs import signs, terminal_banner


class Service(unittest.TestCase):
    def test_local(self):
        self.assertEqual(calls("local")[0], ("pier", 480))
        self.assertEqual(leg("local", "pier"), 6)
        self.assertEqual(destinations("local", "park"), ())
        self.assertEqual(zone("park"), "hills")
        self.assertEqual(signs("local")[0], "lake")

    def test_express(self):
        self.assertEqual(destinations("express", "pier"), ("mill", "lake"))
        self.assertEqual(terminal_banner("express"), "Lake direct")
        self.assertIsNone(leg("express", "lake"))

    def test_missing(self):
        self.assertEqual(calls("tour"), [])
