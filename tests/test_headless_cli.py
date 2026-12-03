import subprocess
import sys
import unittest
from pathlib import Path


class HeadlessCliTest(unittest.TestCase):
    def test_cli_and_job_preparation_without_tkinter(self):
        program = """
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

sys.modules["tkinter"] = None
import cli
from jobs_cli import prepare

with TemporaryDirectory() as directory:
    source = Path(directory) / "sample.mp4"
    source.write_bytes(b"sample")
    _, options, *_ = prepare({
        "sources": [str(source)],
        "ranges": "1:00-1:05,1:05-1:07",
        "output": str(Path(directory) / "output"),
    })
    assert options.manual == ((60.0, 65.0), (65.0, 67.0))
    assert cli.parse_ranges("") == ()
"""
        result = subprocess.run(
            [sys.executable, "-c", program],
            cwd=Path(__file__).resolve().parents[1],
            capture_output=True, text=True, timeout=30,
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_range_validation(self):
        from editorial import parse_ranges, parse_time

        self.assertEqual(parse_time("1:02:03.5"), 3723.5)
        self.assertEqual(parse_ranges(""), ())
        self.assertEqual(parse_ranges("0-1, 1-2"), ((0.0, 1.0), (1.0, 2.0)))
        for value in ("0-0.5", "2-4,3-5", "nan-5", "1:2:3:4-10"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                parse_ranges(value)
