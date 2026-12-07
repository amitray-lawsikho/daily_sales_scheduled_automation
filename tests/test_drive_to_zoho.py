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


class ValuesOnly(unittest.TestCase):
    def test_formulas_become_values(self):
        import os
        import tempfile

        import openpyxl
        from openpyxl.worksheet.formula import ArrayFormula

        from migrate.drive_to_zoho import values_only
        p = os.path.join(tempfile.mkdtemp(), "t.xlsx")
        wb = openpyxl.Workbook(); ws = wb.active; ws.title = "T"
        ws["A1"] = 5; ws["A2"] = "=A1*2"; ws["B1"] = ArrayFormula("B1:B2", "=A1:A2"); ws["A1"].number_format = "0.00"
        wb.save(p)
        values_only(p, {"T": [[5, 5], [10, 10], ["", "x"]]})
        w = openpyxl.load_workbook(p)["T"]
        self.assertEqual([[c.value for c in r] for r in w.iter_rows()], [[5, 5], [10, 10], [None, "x"]])
        self.assertEqual(w["A1"].number_format, "0.00")
