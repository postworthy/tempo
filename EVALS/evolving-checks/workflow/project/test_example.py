import unittest

from courier import Desk


class Example(unittest.TestCase):
    def test_booking(self):
        desk = Desk()
        self.assertTrue(desk.submit("north", 1, 100))
        ticket, cents = desk.take()
        self.assertEqual(cents, 400)
        self.assertTrue(desk.finish(ticket, "OK"))
        self.assertEqual(desk.total(), 400)
