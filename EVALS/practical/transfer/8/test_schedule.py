import unittest
from schedule import replace


class WindowTest(unittest.TestCase):
    def test_at_close(self):
        windows = {"amber": (9, 11)}
        self.assertEqual(replace(windows, "amber", 16, 18), (16, 18))

    def test_backward(self):
        with self.assertRaises(ValueError):
            replace({"amber": (9, 11)}, "amber", 15, 13)
