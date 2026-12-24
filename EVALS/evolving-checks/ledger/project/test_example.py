import unittest
from river import Monitor


class Example(unittest.TestCase):
    def test_first_sample(self):
        monitor = Monitor()
        token = monitor.request("east", "mill")
        monitor.finish(token, 1, 5)
        self.assertEqual(monitor.panel(), ("east", "mill", "ready", "clear"))
