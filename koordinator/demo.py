"""Senaryolar. Önce: .dogrulayici/bin/python fabrika/uret.py"""
import json
from pathlib import Path

from yurutucu import Bilmiyorum, Yurutucu, jcs, zincir_eseri

KOK = Path(__file__).resolve().parent
(KOK / "zincirler").mkdir(exist_ok=True)
U = "metin_araclari"
SENARYOLAR = [
    ("0) YAYIN modu: hiçbir paket RELEASE_READY değil", "yayin", {"metin": "metin"}, "tamsayi",
     [{"girdi": {"metin": "a b c"}, "beklenen": 6}]),
    ("1) Permütasyon sayısı, ayırt edici örneklerle", "aday", {"metin": "ifade"}, "tamsayi",
     [{"girdi": {"metin": "a b c"}, "beklenen": 6}, {"girdi": {"metin": "x y"}, "beklenen": 2}]),
    ("2) Zayıf örnek: 'a b' -> 2", "aday", {"metin": "metin"}, "tamsayi",
     [{"girdi": {"metin": "a b"}, "beklenen": 2}]),
    ("3) Eşit uzunlukta iki zincir aynı örneği geçiyor", "aday", {"liste": "kelime_listesi"}, "liste_listesi",
     [{"girdi": {"liste": []}, "beklenen": [[]]}]),
    ("4) Zincir yok (tarih-bul SP05'te REJECTED, arşivde değil)", "aday", {"metin": "metin"}, "tarih",
     [{"girdi": {"metin": "15 Aralık 2026"}, "beklenen": "2026-12-15"}]),
    ("5) Zincir var, doğrulama geçmiyor", "aday", {"metin": "metin"}, "tamsayi",
     [{"girdi": {"metin": "a b c"}, "beklenen": 42}]),
    ("6) Örnek verilmemiş", "aday", {"metin": "metin"}, "tamsayi", []),
]
for i, (baslik, mod, girdiler, cikti, ornekler) in enumerate(SENARYOLAR):
    print(f"\n== {baslik}  [Runner modu: {mod}] ==")
    y, rapor = Yurutucu(mod), []
    try:
        secilen, dogrulama = y.coz(U, girdiler, cikti, ornekler, maks_derinlik=3, rapor=rapor)
        for n, z, d in rapor[:8]:
            print(f"   {d[:40]:40} {n} adım  {z}")
        eser = zincir_eseri(secilen, U, girdiler, cikti, dogrulama)
        yol = KOK / "zincirler" / f"senaryo-{i}.json"
        yol.write_text(json.dumps(eser, ensure_ascii=False, indent=1) + "\n", "utf-8")
        print(f"   SONUÇ: {Yurutucu.yaz(secilen['plan'])}")
        print(f"   {dogrulama['durma_testi']}; zincir eseri: zincirler/{yol.name}")
    except Bilmiyorum as e:
        for n, z, d in rapor[:8]:
            print(f"   {d[:40]:40} {n} adım  {z}")
        print(f"   BİLMİYORUM: {e}")
    print(f"   (Runner çağrısı: {y.cagri_sayisi})")
