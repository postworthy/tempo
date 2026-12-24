import unittest
import press


class PressTest(unittest.TestCase):
    def test_print_run(self):
        self.assertEqual(press.docket("line", "gloss", 5), "Gloss coat x5 / 95c")
        self.assertEqual(press.charge("plain", 99), 0)

    def test_unavailable(self):
        with self.assertRaises(ValueError):
            press.docket("bench", "gloss", 4)
