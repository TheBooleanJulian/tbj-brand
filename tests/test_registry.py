import unittest

from tbjsync.config import load_manifest

STATUSES = {"", "live", "preview", "not-deployed", "retired"}
STAGES = {"", "live", "near-mvp", "parked", "retire"}


class RegistryTest(unittest.TestCase):
    def test_status_values_are_known(self):
        bad = {n: e.status for n, e in load_manifest().items() if e.status not in STATUSES}
        self.assertEqual(bad, {})

    def test_stage_values_are_known(self):
        m = load_manifest()
        self.assertEqual({n: e.stage for n, e in m.items() if e.stage not in STAGES}, {})
        self.assertEqual([n for n, e in m.items() if e.stage == "near-mvp" and not e.next], [])
