"""Stdlib unittest for the offline cookbook pattern."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
import pattern


class PatternTest(unittest.TestCase):
    def test_sample_normalization(self):
        self.assertEqual(pattern.pattern(pattern.SAMPLE), {"file":"photo.jpg","lat":28.5,"lon":-81.3,"created":"2026-01-02T03:04:05"})

    def test_output_is_json_serializable(self):
        import json
        json.dumps(pattern.pattern(pattern.SAMPLE))


if __name__ == "__main__":
    unittest.main()
