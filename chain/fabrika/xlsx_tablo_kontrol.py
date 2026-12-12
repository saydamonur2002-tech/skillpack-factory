"""XLSX'i beceri kodundan bağımsız, standart kütüphaneyle okur ve beklenen tabloyla karşılaştırır.

Kullanım: python fabrika/xlsx_tablo_kontrol.py <dosya.xlsx> <beklenen.json>
beklenen.json: {"sayfa": ad, "columns": [...], "rows": [[...], ...]}. Sayı hücresi <v> metniyle, metin hücresi
inline string ya da paylaşılan dizgiyle okunur; karşılaştırma metin olarak yapılır.
"""
import json
import re
import sys
import zipfile
import xml.etree.ElementTree as ET

NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}


def oku(yol):
    with zipfile.ZipFile(yol) as z:
        kitap = ET.fromstring(z.read("xl/workbook.xml"))
        sayfa_adi = kitap.find("m:sheets/m:sheet", NS).get("name")
        paylasilan = []
        if "xl/sharedStrings.xml" in z.namelist():
            for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("m:si", NS):
                paylasilan.append("".join(t.text or "" for t in si.iter(f"{{{NS['m']}}}t")))
        sayfa = ET.fromstring(z.read("xl/worksheets/sheet1.xml"))
    satirlar = []
    for row in sayfa.findall("m:sheetData/m:row", NS):
        hucreler = {}
        for c in row.findall("m:c", NS):
            sutun = re.match(r"[A-Z]+", c.get("r")).group(0)
            tur = c.get("t")
            if tur == "inlineStr":
                deger = "".join(t.text or "" for t in c.iter(f"{{{NS['m']}}}t"))
            elif tur == "s":
                deger = paylasilan[int(c.find("m:v", NS).text)]
            else:
                deger = c.find("m:v", NS).text
            hucreler[sutun] = (deger, "sayi" if tur is None else "metin")
        satirlar.append(hucreler)
    return sayfa_adi, satirlar


def main(argv):
    yol, beklenen_yol = argv
    beklenen = json.loads(open(beklenen_yol, encoding="utf-8").read())
    sayfa_adi, satirlar = oku(yol)
    tablo = [[d for _, (d, _) in sorted(s.items(), key=lambda x: (len(x[0]), x[0]))] for s in satirlar]
    turler = [[t for _, (_, t) in sorted(s.items(), key=lambda x: (len(x[0]), x[0]))] for s in satirlar]
    hedef = [beklenen["columns"]] + beklenen["rows"]
    print("sayfa:", sayfa_adi)
    for satir, tur in zip(tablo, turler):
        print(" | ".join(f"{d}{'' if t == 'metin' else '#'}" for d, t in zip(satir, tur)))
    tamam = sayfa_adi == beklenen["sayfa"] and tablo == hedef
    print("sonuc:", "ESIT" if tamam else "FARKLI", "(# = sayı hücresi)")
    return 0 if tamam else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
