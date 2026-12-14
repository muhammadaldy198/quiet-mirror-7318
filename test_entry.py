import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import main

HERE = Path(__file__).resolve().parent

EXPECTED_LINE = "Your ring made another break for the drain. Rescued it off the sink edge and re-proposed. It said yes, obviously. Stuck with me x"


def run_main(path: Path) -> bytes:
    env = dict(os.environ, ENTRY_OUTPUT=str(path))
    subprocess.run([sys.executable, str(HERE / "main.py")], env=env,
                   check=True, capture_output=True)
    return path.read_bytes()


class EntryTest(unittest.TestCase):
    def test_entry(self):
        with tempfile.TemporaryDirectory() as tmp:
            first = run_main(Path(tmp) / "a" / "entry.txt")
            second = run_main(Path(tmp) / "b" / "entry.txt")
        self.assertEqual(first, second)
        text = first.decode("utf-8")
        self.assertEqual(text, main.LINE + "\n")
        self.assertEqual(main.LINE, EXPECTED_LINE)
        line = text[:-1]
        self.assertNotIn("\n", line)
        self.assertNotIn("\r", line)
        self.assertEqual(line, line.strip())
        self.assertTrue(1 <= len(line) <= 140, len(line))


if __name__ == "__main__":
    unittest.main()


