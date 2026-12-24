import unittest
import quay


class Port(list):
    def send(self, op, tag):
        self.append((op, tag))


class TestQuay(unittest.TestCase):
    def test_events(self):
        for job, ops in [(quay.unload, "latch lift release"),
                         (quay.inspect, "latch scan release"),
                         (quay.survey, "scan")]:
            port = Port()
            job(port, "A")
            self.assertEqual(port, [(op, "A") for op in ops.split()])
