"""Amit, 17 Dec 2026: report files go to the matching Amit folders in Zoho WorkDrive (Google Drive kept while it lasts)."""
import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


class ZohoUpload(unittest.TestCase):
    def test_folders_and_paths(self):
        s = json.loads((ROOT / "config/settings.json").read_text())
        d = json.loads((ROOT / "config/dsc.json").read_text())
        self.assertEqual(s["zoho_report_folder_id"], "y2fj8b7e15bd7875e4c55bad8e38619261dab")   # Partwise Data
        self.assertEqual(d["zoho_folder_id"], "y2fj83b279a30885741e2b8052d27948eed45")          # Daily Sales Check
        self.assertIn("zoho_upload.upload", (ROOT / "dsc/publish.py").read_text())
        self.assertIn("publish_zoho", (ROOT / "partwise/__main__.py").read_text())
        src = (ROOT / "zoho_upload.py").read_text()
        self.assertIn("CALL_SUPABASE_KEY", src)
        self.assertNotIn("print(key", src)

    def test_targets_from_zoho(self):
        d = json.loads((ROOT / "config/dsc.json").read_text())
        self.assertEqual(d["targets_csv_url"], "https://zoho-sheets-mirror.amitray.workers.dev/read/monthwise.csv")
        self.assertIn('CFG.get("targets_csv_url")', (ROOT / "dsc/sources.py").read_text())


if __name__ == "__main__":
    unittest.main()


class CallsKept(unittest.TestCase):
    def test_calls_kept_from(self):
        """Amit, 23 Dec 2026: Calling Analytics keeps calls from the 1st of last month."""
        from datetime import date
        from dsc.analysis import calls_kept_from
        self.assertEqual(calls_kept_from(date(2026, 12, 23)), date(2026, 11, 1))
        self.assertEqual(calls_kept_from(date(2027, 1, 1)), date(2026, 12, 1))
