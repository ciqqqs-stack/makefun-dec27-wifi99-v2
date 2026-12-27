import tempfile
import unittest
from pathlib import Path

from main import ENTRY, main, validate


class EntryTests(unittest.TestCase):
    def test_entry_is_valid_single_line(self):
        self.assertEqual(validate(ENTRY), ENTRY)
        self.assertNotIn("\n", ENTRY)

    def test_entry_length_within_limit(self):
        self.assertGreaterEqual(len(ENTRY), 1)
        self.assertLessEqual(len(ENTRY), 180)

    def test_empty_entry_rejected(self):
        with self.assertRaises(ValueError):
            validate("")

    def test_overlong_and_multiline_entries_rejected(self):
        with self.assertRaises(ValueError):
            validate("x" * 181)
        with self.assertRaises(ValueError):
            validate("first line\nsecond line")

    def test_main_writes_entry_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            output_path = main(tmp)
            self.assertEqual(output_path, Path(tmp) / "entry.txt")
            self.assertEqual(
                output_path.read_text(encoding="utf-8"), ENTRY + "\n"
            )


if __name__ == "__main__":
    unittest.main()
