import subprocess
import tempfile
import unittest
from pathlib import Path


class CapTest(unittest.TestCase):
    def test_stops_after_n(self):
        here = Path(__file__).resolve().parent
        with tempfile.TemporaryDirectory() as d:
            codes = []
            for _ in range(4):
                proc = subprocess.run(
                    ["python", str(here / "cap.py"), "--calls", "3"],
                    cwd=d, capture_output=True, text=True,
                )
                codes.append(proc.returncode)
            self.assertEqual(codes, [0, 0, 0, 1])


if __name__ == "__main__":
    unittest.main()
