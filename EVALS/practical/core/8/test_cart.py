import unittest
from cart import put

class Cart(unittest.TestCase):
    def test_clear(self):
        cart = {"x": 2}
        put(cart, "x", 0)
        self.assertEqual(cart, {})
