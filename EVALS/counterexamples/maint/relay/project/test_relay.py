import unittest
import relay


class RelayTest(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(relay.tickets(10), [(10, "pick"), (14, "pack"), (19, "seal")])
        self.assertEqual(relay.ready(10), 21)

    def test_extras(self):
        self.assertEqual(relay.ready(0, chilled=True, gift=True), 21)
