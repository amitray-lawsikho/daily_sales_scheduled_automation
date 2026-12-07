import unittest

from migrate.drive_to_zoho import clean, stem


class DriveToZoho(unittest.TestCase):
    def test_names(self):
        self.assertEqual(clean("a/b: c?"), "a-b- c-")
        self.assertEqual(clean("  "), "untitled")
        self.assertEqual(stem("Report.XLSX"), "report")
        self.assertEqual(stem("Notes.pdf"), "notes.pdf")


if __name__ == "__main__":
    unittest.main()
