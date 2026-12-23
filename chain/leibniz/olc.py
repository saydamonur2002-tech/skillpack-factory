"""Ölçüm: leibniz-ayir çözümlemelerini TRmorph'un kendi test dosyalarıyla (test/*.test) karşılaştırır.

Kullanım: python3 olc.py <TRmorph klonunun yolu> [-v]
Test satırı: A;A;söz;çözümleme (kabul: çözümleme çıkmalı) ya da A;R;söz;çözümleme (ret: çıkmamalı; çözümleme boşsa
söz hiç çözümlenmemeli). G ile başlayan üretim satırları sayılmaz. Beklenenler TRmorph yazarınındır.
"""
import importlib.util
import sys
from pathlib import Path

BURASI = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("ayir", BURASI / "beceriler" / "leibniz-ayir" / "perform.py")
ayir = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ayir)


def olc(kaynak, ayrinti=False):
    toplam = {"kabul": [0, 0], "ret": [0, 0]}
    for dosya in sorted((Path(kaynak) / "test").glob("*.test")):
        gecen = kalan = 0
        for satir in dosya.read_text(encoding="utf-8").splitlines():
            alan = satir.split(";")
            if len(alan) < 4 or alan[0] != "A" or alan[1] not in "AR" or " " in alan[2] or not alan[2]:
                continue
            try:
                cikan = set(ayir.cozumle(alan[2]))
            except OverflowError:
                cikan = None
            if alan[1] == "A":
                tamam = cikan is not None and alan[3] in cikan
            else:
                tamam = cikan is not None and (alan[3] not in cikan if alan[3] else not cikan)
            tur = "kabul" if alan[1] == "A" else "ret"
            toplam[tur][0] += tamam
            toplam[tur][1] += 1
            gecen += tamam
            kalan += not tamam
            if ayrinti and not tamam:
                print("  ", dosya.name, satir, "->", sorted(cikan)[:4] if cikan is not None else "SINIR")
        print(f"{dosya.name:28} geçen {gecen:4}  kalan {kalan:4}")
    print("TOPLAM", toplam)
    return toplam


if __name__ == "__main__":
    olc(sys.argv[1], "-v" in sys.argv)
