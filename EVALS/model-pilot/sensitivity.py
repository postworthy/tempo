"""Exploratory check. Run only inside an inspected synthetic submission with -IB."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path.cwd()))
from store import Store

original = Store.send


def duplicate(self, *args, **kwargs):
    original(self, *args, **kwargs)
    return original(self, *args, **kwargs)


if __name__ == "__main__":
    Store.send = duplicate
    suite = unittest.defaultTestLoader.discover(".")
    result = unittest.TextTestRunner().run(suite)
    print("errors", len(result.errors), "failures", len(result.failures))
    sys.exit(not result.wasSuccessful())
