"""XLSX çıktısını beceri kodundan bağımsız, yalnız standart kütüphaneyle okur ve beklenen sonuçla karşılaştırır."""

import json
import sys
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
      "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
      "rel": "http://schemas.openxmlformats.org/package/2006/relationships"}
SHEET = "Aylık satış"
HEADER = ["Ay", "Toplam", "Para birimi"]


def read_sheets(path):
    with zipfile.ZipFile(path) as zf:
        shared = []
        if "xl/sharedStrings.xml" in zf.namelist():
            for si in ET.fromstring(zf.read("xl/sharedStrings.xml")).findall("m:si", NS):
                shared.append("".join(t.text or "" for t in si.iter(f"{{{NS['m']}}}t")))
        wb = ET.fromstring(zf.read("xl/workbook.xml"))
        rels = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
        targets = {r.get("Id"): r.get("Target") for r in rels.findall("rel:Relationship", NS)}
        sheets = {}
        for sheet in wb.find("m:sheets", NS).findall("m:sheet", NS):
            target = targets[sheet.get(f"{{{NS['r']}}}id")].lstrip("/")
            target = target if target.startswith("xl/") else "xl/" + target
            rows = []
            for row in ET.fromstring(zf.read(target)).iter(f"{{{NS['m']}}}row"):
                cells = []
                for c in row.findall("m:c", NS):
                    kind, v = c.get("t"), c.find("m:v", NS)
                    if kind == "s":
                        cells.append(("text", shared[int(v.text)]))
                    elif kind == "inlineStr":
                        cells.append(("text", "".join(t.text or "" for t in c.iter(f"{{{NS['m']}}}t"))))
                    else:
                        cells.append(("number" if kind in (None, "n") else kind, v.text if v is not None else None))
                rows.append(cells)
            sheets[sheet.get("name")] = rows
        return sheets


def check(xlsx_path, expected_path):
    """Sorun listesi döner; boşsa XLSX beklenen sonuçla eşleşiyor."""
    expected = json.loads(Path(expected_path).read_text(encoding="utf-8"))
    sheets = read_sheets(xlsx_path)
    problems = []
    if list(sheets) != [SHEET]:
        return [f"sayfa adları {list(sheets)}, beklenen ['{SHEET}']"]
    rows = sheets[SHEET]
    want = [[("text", h) for h in HEADER]] + [
        [("text", r["month"]), ("text", r["total"]), ("text", expected["currency"])]
        for r in expected["monthly_totals"]]
    if len(rows) != len(want):
        problems.append(f"satır sayısı {len(rows)}, beklenen {len(want)}")
    for i, (got, exp) in enumerate(zip(rows, want), 1):
        if got != exp:
            problems.append(f"satır {i}: {got} != {exp}")
    return problems


if __name__ == "__main__":
    found = check(sys.argv[1], sys.argv[2])
    print("XLSX EŞLEŞİYOR" if not found else "\n".join(found))
    raise SystemExit(1 if found else 0)
