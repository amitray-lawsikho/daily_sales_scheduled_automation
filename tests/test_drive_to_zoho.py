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
        p = os.path.join(tempfile.mkdtemp(), "f")   # no extension, as in the job
        wb = openpyxl.Workbook(); ws = wb.active; ws.title = "T"
        ws["A1"] = 5; ws["A2"] = "=A1*2"; ws["B1"] = ArrayFormula("B1:B2", "=A1:A2"); ws["A1"].number_format = "0.00"
        wb.save(p)
        values_only(p, {"T": [[5, 5], [10, 10], ["", "x"]]})
        import io
        w = openpyxl.load_workbook(io.BytesIO(open(p, "rb").read()))["T"]
        self.assertEqual([[c.value for c in r] for r in w.iter_rows()], [[5, 5], [10, 10], [None, "x"]])
        self.assertEqual(w["A1"].number_format, "0.00")

    def test_phone_in_date_cell(self):
        import io
        import os
        import tempfile

        import openpyxl

        from migrate.drive_to_zoho import values_only
        p = os.path.join(tempfile.mkdtemp(), "f")
        wb = openpyxl.Workbook(); ws = wb.active; ws.title = "T"
        ws["A1"] = 8898036999; ws["A1"].number_format = "dd/mm/yyyy"; ws["B1"] = "=A1"
        wb.save(p)
        values_only(p, {"T": [[8898036999, 8898036999]]})
        w = openpyxl.load_workbook(io.BytesIO(open(p, "rb").read()))["T"]
        self.assertEqual((w["A1"].value, w["B1"].value), (8898036999, 8898036999))


class Notebook(unittest.TestCase):
    def test_py(self):
        import json
        import os
        import tempfile

        from migrate.drive_to_zoho import notebook_to_py
        p = os.path.join(tempfile.mkdtemp(), "n")
        json.dump({"cells": [{"cell_type": "markdown", "source": ["# Title\n", "note"]},
                             {"cell_type": "code", "source": ["x = 1\n", "print(x)"], "outputs": [{"text": "1"}]}]}, open(p, "w"))
        self.assertEqual(notebook_to_py(p, "Report.ipynb"), "Report.py")
        self.assertEqual(open(p).read(), "# %% [markdown]\n# # Title\n# note\n\n# %%\nx = 1\nprint(x)\n")
