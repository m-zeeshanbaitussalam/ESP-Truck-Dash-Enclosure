import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class TestTruckDash(unittest.TestCase):
    def test_step_files_present(self):
        steps = list((ROOT / "step").glob("*.STEP"))
        self.assertEqual(len(steps), 3)
        for s in steps:
            self.assertGreater(s.stat().st_size, 100_000)


if __name__ == "__main__":
    unittest.main()
