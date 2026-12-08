"""Copy a Google Drive folder, with all its subfolders, into a Zoho WorkDrive folder (Amit, 7 Dec 2026: the
company moves to Zoho). Run by .github/workflows/drive_to_zoho.yml, never on a laptop.

Google: the repo's GOOGLE_OAUTH_* secrets (amitray@lawsikho.in, Drive scope), read only.
Zoho:   ZOHO_CLIENT_ID / ZOHO_CLIENT_SECRET (a Self Client at api-console.zoho.in) and a one-time grant code
        given to the run (ZOHO_GRANT_CODE); it is exchanged at the start and the token lives only in memory.

Google Sheets / Docs / Slides go across as .xlsx / .docx / .pptx (the WorkDrive team folder converts them to
Zoho Sheet / Writer / Show), everything else as it is. A shortcut copies what it points to (file or folder)
under the shortcut's name. Forms and other Google-only types are listed, not copied.
Safe to run again: a file or folder whose name is already in the Zoho folder is skipped.
Prints names only, never file contents."""
import argparse
import csv
import os
import re
import sys
import tempfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor
import urllib.parse

import openpyxl
import requests

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from partwise.sources import google_session  # noqa: E402

DRIVE = "https://www.googleapis.com/drive/v3/files"
FOLDER = "application/vnd.google-apps.folder"
SHORTCUT = "application/vnd.google-apps.shortcut"
EXPORT = {  # Google type -> (export mime, extension)
    "application/vnd.google-apps.spreadsheet": ("application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", ".xlsx"),
    "application/vnd.google-apps.document": ("application/vnd.openxmlformats-officedocument.wordprocessingml.document", ".docx"),
    "application/vnd.google-apps.presentation": ("application/vnd.openxmlformats-officedocument.presentationml.presentation", ".pptx"),
    "application/vnd.google-apps.drawing": ("application/pdf", ".pdf"),
    "application/vnd.google-apps.script": ("application/vnd.google-apps.script+json", ".json"),
}
SHEETS = "https://sheets.googleapis.com/v4/spreadsheets/"
SHEET_MIME = "application/vnd.google-apps.spreadsheet"
SIMPLE_MAX = 240 * 1024 * 1024  # bigger files go through WorkDrive's stream upload


def clean(name: str) -> str:
    return re.sub(r'[\\/:"<>|?\x00-\x1f]', "-", name).strip() or "untitled"


def stem(name: str) -> str:
    n = name.lower().strip()
    for ext in (".xlsx", ".docx", ".pptx", ".xls", ".doc", ".ppt", ".csv"):
        if n.endswith(ext):
            return n[: -len(ext)]
    return n


# ------------------------------------------------------------------ Google
class Drive:
    def __init__(self):
        self.s = google_session()

    def get(self, url, **kw):  # noqa
        """GET with waits on Google's per-minute limits and short outages (Amit, 7 Dec 2026: 95 sheets hit 429)."""
        for i in range(8):
            try:
                r = self.s.get(url, timeout=300, **kw)
            except requests.RequestException:
                if i == 7:
                    raise
                time.sleep(min(120, 10 * 2 ** i)); continue
            if r.status_code not in (429, 500, 502, 503, 504) or i == 7:
                return r
            time.sleep(min(120, 10 * 2 ** i))

    def children(self, fid):
        out, tok = [], None
        while True:
            r = self.get(DRIVE, params={
                "q": f"'{fid}' in parents and trashed = false", "pageSize": 1000, "pageToken": tok,
                "fields": "nextPageToken, files(id, name, mimeType, size, shortcutDetails, exportLinks)",
                "supportsAllDrives": "true", "includeItemsFromAllDrives": "true"})
            r.raise_for_status()
            j = r.json(); out += j.get("files", []); tok = j.get("nextPageToken")
            if not tok:
                return out

    def meta(self, fid):
        r = self.get(f"{DRIVE}/{fid}", params={"fields": "id, name, mimeType, size, exportLinks", "supportsAllDrives": "true"})
        r.raise_for_status()
        return r.json()

    def sheet_values(self, sid):
        """Every tab's values as Google shows them now (dates as serial numbers, so the cell format still applies)."""
        r = self.get(SHEETS + sid, params={"fields": "sheets.properties.title"})
        r.raise_for_status()
        titles = [t["properties"]["title"] for t in r.json().get("sheets", [])]
        out = {}
        for i in range(0, len(titles), 20):
            part = titles[i:i + 20]
            r = self.get(SHEETS + sid + "/values:batchGet", params={
                "ranges": ["'" + t.replace("'", "''") + "'" for t in part], "valueRenderOption": "UNFORMATTED_VALUE",
                "dateTimeRenderOption": "SERIAL_NUMBER"})
            r.raise_for_status()
            for t, vr in zip(part, r.json().get("valueRanges", [])):
                out[t] = vr.get("values", [])
        return out

    def download(self, f, path):
        """Write the file to path; returns the file name to use in Zoho."""
        mt = f["mimeType"]
        if mt in EXPORT:
            emime, ext = EXPORT[mt]
            name = clean(f["name"]) + ("" if f["name"].lower().endswith(ext) else ext)
            r = self.get(f"{DRIVE}/{f['id']}/export", params={"mimeType": emime}, stream=True)
            if r.status_code == 403 and "exportSizeLimitExceeded" in r.text:   # over 10 MB: use the export link
                link = (f.get("exportLinks") or self.meta(f["id"]).get("exportLinks") or {}).get(emime)
                if not link:
                    raise RuntimeError("too big to export and no export link")
                r = self.get(link, stream=True)
        else:
            name = clean(f["name"])
            r = self.get(f"{DRIVE}/{f['id']}", params={"alt": "media", "supportsAllDrives": "true"}, stream=True)
        if r.status_code >= 300 and mt == SHEET_MIME:
            # Google would not export it (409 / too big): build it from the tabs' values instead
            plain_workbook(path, self.sheet_values(f["id"]))
            return name
        if r.status_code >= 300:
            raise RuntimeError(f"Google {r.status_code}: {r.text[:200]}")
        with open(path, "wb") as fh:
            for chunk in r.iter_content(1 << 20):
                fh.write(chunk)
        if mt == "application/vnd.google.colaboratory" or name.lower().endswith(".ipynb"):
            name = notebook_to_py(path, name)
        elif mt == SHEET_MIME:
            vals = self.sheet_values(f["id"])
            try:
                values_only(path, vals)
            except Exception:   # Google's file has characters the Excel reader rejects: values only, no formatting
                plain_workbook(path, vals)
        elif name.lower().endswith((".xlsx", ".xlsm")):
            values_only(path, None)
        return name


def notebook_to_py(path, name):
    """A Colab / Jupyter notebook as a plain .py file (Amit, 7 Dec 2026): code cells as they are, text cells as
    comments, outputs left out. Returns the new name."""
    import json
    with open(path, encoding="utf-8") as fh:
        nb = json.load(fh)
    out = []
    for cell in nb.get("cells", []):
        src = cell.get("source", "")
        src = "".join(src) if isinstance(src, list) else str(src)
        if not src.strip():
            continue
        if cell.get("cell_type") == "code":
            out.append("# %%\n" + src.rstrip() + "\n")
        else:
            out.append("# %% [markdown]\n" + "\n".join("# " + line for line in src.rstrip().splitlines()) + "\n")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(out))
    base = name[:-6] if name.lower().endswith(".ipynb") else name
    return base + ".py"


def plain_workbook(path, google_values):
    """A workbook of the values alone, one tab per Google tab, for files the reader cannot open."""
    import re as _re
    wb = openpyxl.Workbook()
    wb.remove(wb.active)
    bad = _re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")
    for title, rows in google_values.items():
        ws = wb.create_sheet(_re.sub(r"[\\/*?:\[\]]", "-", title)[:31] or "Sheet")
        for row in rows:
            ws.append([bad.sub("", v) if isinstance(v, str) else v for v in row])
    if not wb.worksheets:
        wb.create_sheet("Sheet")
    wb.save(path)


def values_only(path, google_values):
    """Paste-as-values (Amit, 7 Dec 2026: formulas pointing at other Google files broke in Zoho): every formula cell
    gets the value Google shows now (or, for an Excel file, the value Excel saved), formatting kept."""
    from openpyxl.worksheet.formula import ArrayFormula, DataTableFormula
    import io
    import warnings
    raw = open(path, "rb").read()   # read as bytes: openpyxl refuses a path without an .xlsx extension
    with warnings.catch_warnings():
        # a big number (a phone) in a date-formatted cell is not a date: openpyxl turns it into #VALUE!,
        # which is put right below from Google's own value (Amit, 7 Dec 2026)
        warnings.simplefilter("ignore")
        wb = openpyxl.load_workbook(io.BytesIO(raw))
        cached = None if google_values is not None else openpyxl.load_workbook(io.BytesIO(raw), data_only=True)
    if google_values is None and not any(
            isinstance(c.value, (ArrayFormula, DataTableFormula)) or (isinstance(c.value, str) and c.value.startswith("="))
            for ws in wb.worksheets for row in ws.iter_rows() for c in row):
        return   # an Excel file with no formulas goes across untouched
    for ws in wb.worksheets:
        vals = (google_values or {}).get(ws.title, [])
        cws = cached[ws.title] if cached is not None else None
        for row in ws.iter_rows():
            for c in row:
                v = c.value
                if isinstance(v, (ArrayFormula, DataTableFormula)) or (isinstance(v, str) and v.startswith("=")):
                    if cws is not None:
                        c.value = cws.cell(row=c.row, column=c.column).value
                    else:
                        r, k = c.row - 1, c.column - 1
                        c.value = vals[r][k] if r < len(vals) and k < len(vals[r]) else None
                    if c.value == "":
                        c.value = None
                elif c.data_type == "e" and google_values is not None:   # see the note above
                    r, k = c.row - 1, c.column - 1
                    gv = vals[r][k] if r < len(vals) and k < len(vals[r]) else None
                    if gv not in (None, "") and not (isinstance(gv, str) and gv.startswith("#")):
                        c.value = gv
                        c.number_format = "General"
        # array results that spill into cells the export left empty
        if google_values is not None:
            for r, line in enumerate(vals, start=1):
                for k, v in enumerate(line, start=1):
                    if v not in ("", None) and ws.cell(row=r, column=k).value is None:
                        ws.cell(row=r, column=k).value = v
    wb.save(path)


# ------------------------------------------------------------------ Zoho
class Zoho:
    API = "https://www.zohoapis.in/workdrive/api/v1"
    STREAM = "https://upload.zoho.in/workdrive-api/v1/stream/upload"
    ACCOUNTS = "https://accounts.zoho.in/oauth/v2/token"

    def __init__(self, cid, secret, code):
        self.cid, self.secret = cid, secret
        r = requests.post(self.ACCOUNTS, data={"grant_type": "authorization_code", "client_id": cid,
                                                "client_secret": secret, "code": code})
        j = r.json()
        if "access_token" not in j:
            raise SystemExit(f"Zoho sign-in failed ({j.get('error', r.status_code)}). The grant code is used once and "
                             "lasts only the minutes chosen when it was made: make a new one and run again.")
        self.refresh, self.token, self.t0 = j.get("refresh_token"), j["access_token"], time.time()

    def h(self, extra=None):
        if time.time() - self.t0 > 50 * 60 and self.refresh:
            j = requests.post(self.ACCOUNTS, data={"grant_type": "refresh_token", "client_id": self.cid,
                                                    "client_secret": self.secret, "refresh_token": self.refresh}).json()
            self.token, self.t0 = j["access_token"], time.time()
        return {"Authorization": f"Zoho-oauthtoken {self.token}", "Accept": "application/vnd.api+json", **(extra or {})}

    def call(self, method, url, **kw):
        for i in range(6):
            r = requests.request(method, url, headers=self.h(kw.pop("headers", None)), timeout=600, **kw)
            if r.status_code in (429, 500, 502, 503, 504):
                time.sleep(min(60, 5 * 2 ** i)); continue
            return r
        return r

    def names(self, fid):
        """Name (lower case) -> (id, is_folder) of what is already in a Zoho folder."""
        out, off = {}, 0
        while True:
            r = self.call("GET", f"{self.API}/files/{fid}/files", params={"page[limit]": 50, "page[offset]": off})
            if r.status_code >= 300:
                raise RuntimeError(f"Zoho list {r.status_code}: {r.text[:200]}")
            items = r.json().get("data", [])
            for it in items:
                a = it["attributes"]
                out[a["name"].lower()] = (it["id"], a.get("is_folder") or a.get("type") == "folder")
            if len(items) < 50:
                return out
            off += 50

    def mkdir(self, parent, name):
        r = self.call("POST", f"{self.API}/files", headers={"Content-Type": "application/json"},
                      json={"data": {"attributes": {"name": name, "parent_id": parent}, "type": "files"}})
        if r.status_code >= 300:
            raise RuntimeError(f"Zoho folder {r.status_code}: {r.text[:200]}")
        return r.json()["data"]["id"]

    def upload(self, parent, name, path):
        size = os.path.getsize(path)
        if size <= SIMPLE_MAX:
            with open(path, "rb") as fh:
                r = self.call("POST", f"{self.API}/upload", params={"parent_id": parent, "filename": name,
                                                                     "override-name-exist": "false"},
                              files={"content": (name, fh)})
        else:
            with open(path, "rb") as fh:
                r = self.call("POST", self.STREAM, data=fh, headers={
                    "x-filename": urllib.parse.quote(name), "x-parent_id": parent, "upload-id": str(int(time.time() * 1000)),
                    "x-streammode": "1", "Content-Length": str(size)})
        if r.status_code >= 300:
            raise RuntimeError(f"Zoho upload {r.status_code}: {r.text[:200]}")


# ------------------------------------------------------------------ copy
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--drive-folder", required=True)
    ap.add_argument("--zoho-folder", default="")
    ap.add_argument("--dry-run", default="false")
    a = ap.parse_args()
    dry = a.dry_run.lower() == "true"
    g = Drive()
    z = None if dry else Zoho(os.environ["ZOHO_CLIENT_ID"].strip(), os.environ["ZOHO_CLIENT_SECRET"].strip(),
                              os.environ["ZOHO_GRANT_CODE"].strip())
    log, stats = [], {"copied": 0, "skipped (already there)": 0, "not copied": 0, "folders": 0, "bytes": 0}
    tmp = tempfile.mkdtemp()
    lock = threading.Lock()
    seen = {a.drive_folder}

    def walk(gid, zid, path, only=None):
        kids = sorted(only or g.children(gid), key=lambda f: (f["mimeType"] != FOLDER, f["name"].lower()))
        have = {} if dry else z.names(zid)
        have_stems = {stem(k) for k in have}
        jobs = []
        for f in kids:
            mt, where = f["mimeType"], f"{path}/{f['name']}"
            try:
                if mt == SHORTCUT:
                    tid = (f.get("shortcutDetails") or {}).get("targetId")
                    tgt = g.meta(tid) if tid else None
                    if not tgt:
                        log.append((where, "not copied", "shortcut to a file that is gone or not shared")); stats["not copied"] += 1
                        continue
                    f = {**tgt, "name": f["name"]}; mt = f["mimeType"]
                if mt == FOLDER:
                    if f["id"] in seen:   # a shortcut back to a folder already copied
                        log.append((where, "not copied", "folder already copied elsewhere in this tree")); stats["not copied"] += 1
                        continue
                    seen.add(f["id"])
                    stats["folders"] += 1
                    name = clean(f["name"])
                    if dry:
                        walk(f["id"], None, where); continue
                    hit = have.get(name.lower())
                    sub = hit[0] if hit else z.mkdir(zid, name)
                    walk(f["id"], sub, where)
                    continue
                if mt.startswith("application/vnd.google-apps.") and mt not in EXPORT:
                    log.append((where, "not copied", f"Google-only type ({mt.rsplit('.', 1)[-1]})")); stats["not copied"] += 1
                    continue
                if not dry and stem(clean(f["name"])) in {stem(k) for k in have}:
                    log.append((where, "skipped", "already in Zoho")); stats["skipped (already there)"] += 1
                    continue
                if dry:
                    log.append((where, "would copy", "")); stats["copied"] += 1
                    stats["bytes"] += int(f.get("size") or 0)
                    continue
                jobs.append((f, where))
            except Exception as e:  # one bad file never stops the copy
                with lock:
                    log.append((where, "not copied", str(e)[:200])); stats["not copied"] += 1
                print(f"NOT COPIED {where}: {str(e)[:200]}", flush=True)

        def copy_one(job):   # 4 files at a time (Amit, 7 Dec 2026: one at a time was too slow)
            f, where = job
            p = os.path.join(tmp, f"f{threading.get_ident()}")
            try:
                name = g.download(f, p)
                with lock:
                    base, n = name, 2
                    while stem(name) in have_stems:   # two Drive files with one name in the same folder
                        root, dot, ext = base.rpartition(".")
                        name = f"{root} ({n}).{ext}" if dot else f"{base} ({n})"; n += 1
                    have_stems.add(stem(name))
                size = os.path.getsize(p)
                z.upload(zid, name, p)
                with lock:
                    log.append((where, "copied", name)); stats["copied"] += 1; stats["bytes"] += size
                    if stats["copied"] % 25 == 0:
                        print(f"{stats['copied']} files copied, {stats['bytes'] / 1e6:,.0f} MB", flush=True)
            except Exception as e:  # one bad file never stops the copy
                with lock:
                    log.append((where, "not copied", str(e)[:200])); stats["not copied"] += 1
                print(f"NOT COPIED {where}: {str(e)[:200]}", flush=True)
            finally:
                if os.path.exists(p):
                    os.remove(p)

        if jobs:
            with ThreadPoolExecutor(4) as pool:
                list(pool.map(copy_one, jobs))

    # several folders in one run (one grant code): comma-separated, in the same order on both sides
    zs = a.zoho_folder.split(",") if a.zoho_folder else []
    for i, d in enumerate(x.strip() for x in a.drive_folder.split(",")):
        seen.clear(); seen.add(d)   # each folder is copied whole, even what another copied folder shortcuts to
        zid, tag = zs[i].strip() if i < len(zs) else "", "" if "," not in a.drive_folder else f"[{i + 1}]"
        m = g.meta(d)
        if m["mimeType"] == FOLDER:
            walk(d, zid, tag)
        else:   # a single file (Amit, 8 Dec 2026): copied into the given Zoho folder
            walk(None, zid, tag, only=[m])
    with open("copy_report.csv", "w", newline="") as fh:
        csv.writer(fh).writerows([("path", "result", "note")] + log)
    lines = [f"## Drive → Zoho {'(dry run)' if dry else ''}", "",
             *(f"- {k}: {v:,}" if k != "bytes" else f"- size: {v / 1e6:,.0f} MB" for k, v in stats.items()), ""]
    nc = [r for r in log if r[1] == "not copied"]
    if nc:
        lines += ["### Not copied", "", *(f"- {p} — {n}" for p, _, n in nc[:300])]
    out = "\n".join(lines)
    print(out)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        open(os.environ["GITHUB_STEP_SUMMARY"], "a").write(out + "\n")


if __name__ == "__main__":
    main()
