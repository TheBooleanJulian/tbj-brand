import unittest

from tbjsync.config import load_manifest

STATUSES = {"", "live", "preview", "not-deployed", "retired"}


class RegistryTest(unittest.TestCase):
    def test_status_values_are_known(self):
        bad = {n: e.status for n, e in load_manifest().items() if e.status not in STATUSES}
        self.assertEqual(bad, {})
