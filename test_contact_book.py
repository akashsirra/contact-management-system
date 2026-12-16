import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / "contact_book.py"


class ContactBookTest(unittest.TestCase):
    def setUp(self):
        self.work = tempfile.TemporaryDirectory()
        self.addCleanup(self.work.cleanup)
        self.data = Path(self.work.name) / "contacts.json"

    def cli(self, choices):
        return subprocess.run(
            [sys.executable, str(SCRIPT)], input=choices, text=True,
            encoding="utf-8", cwd=self.work.name, capture_output=True, timeout=5
        )

    def test_add_view_and_delete_persist(self):
        add = self.cli("1\nBéa\n0123\n4\n")
        self.assertEqual(add.returncode, 0, add.stderr)
        self.assertEqual(json.loads(self.data.read_text(encoding="utf-8")), {"Béa": "0123"})
        view = self.cli("2\n4\n")
        self.assertEqual(view.returncode, 0, view.stderr)
        self.assertIn("Béa : 0123", view.stdout)
        delete = self.cli("3\nBéa\n4\n")
        self.assertEqual(delete.returncode, 0, delete.stderr)
        self.assertEqual(json.loads(self.data.read_text(encoding="utf-8")), {})

    def test_invalid_data_is_never_overwritten(self):
        for original in (b'{"truncated":', b'[]', b'{"Name": 123}', b'\xff'):
            with self.subTest(original=original):
                self.data.write_bytes(original)
                result = self.cli("1\nOther\n123\n4\n")
                self.assertEqual(result.returncode, 1)
                self.assertIn("Existing data was not changed", result.stderr)
                self.assertEqual(self.data.read_bytes(), original)

    def test_empty_book_and_eof(self):
        result = self.cli("2\n")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("No contacts saved yet.", result.stdout)
        self.assertFalse(self.data.exists())


if __name__ == "__main__":
    unittest.main()
