"""Türkçe kümeleri kök sözlüğünden kurar (deney, 23 Ara 2026). Kullanım: python3 kur.py  (bu klasörde)

Usta: "basit küme mimarisi". Türkçe ayrı katmandır; kökler türüne göre ayrı kümelere konur. Tür sözlüğün kendi
işaretinden gelir, tahmin yok: [P:...] işareti varsa o; işaret yoksa -mek/-mak ile biten fiil, geri kalan ad.
Her kümenin asalları 2'den başlar; kümeler birbirini okumaz; köprü etiket adıdır ("kopru": kod parçası tablosundaki
özellik adı). Köprü yalnız üç türde vardır: fiil -> eylem, sıfat -> nitelik, ad -> nesne. Öteki türlerin kümesi
kurulur ama kod diline köprüsü yoktur (Claude'un kararı değil: tasarım onlara rol vermiyor).
Bir küme en çok 4.096 satır tutar (Leibniz okuyucunun sınırı); aşan tür sırayla bölünür: ad-1, ad-2, ..."""
import json
import re
from pathlib import Path

BURASI = Path(__file__).resolve().parent
SINIR = 4096
TUR = {"Adj": "sifat", "Noun": "ad", "Verb": "fiil", "Adv": "zarf", "Interj": "unlem", "Dup": "ikileme", "Conj": "baglac",
       "Punc": "noktalama", "Num": "sayi", "Postp": "edat", "Det": "belirtec", "Pron": "zamir", "Ques": "soru"}
KOPRU = {"fiil": "eylem", "sifat": "nitelik", "ad": "nesne"}

turler = {}
for satir in (BURASI / "master-dictionary.dict").read_text(encoding="utf-8").splitlines():
    satir = satir.strip()
    if not satir or satir.startswith("#"):
        continue
    m = re.match(r"^(.*?)\s*(?:\[(.*)\])?$", satir)
    soz, isaret = m.group(1).strip(), m.group(2) or ""
    p = [x.strip()[2:] for x in isaret.split(";") if x.strip().startswith("P:")]
    if p:
        tur = TUR.get(re.split(r"[ ,]", p[0].strip())[0])
        if tur is None:
            continue
    else:
        tur = "fiil" if soz.endswith(("mek", "mak")) else "ad"
    if not soz or soz != soz.lower() or " " in soz:
        continue   # özel ad (büyük harfli) ve çok kelimeli girdi kümeye girmez
    if tur == "fiil" and soz.endswith(("mek", "mak")):
        soz = soz[:-3]   # fiil kökü mastarsız gövdedir (repodaki kök bulma böyle bekler)
    turler.setdefault(tur, set()).add(soz)

for eski in BURASI.glob("kume-*.json"):
    eski.unlink()
ozet = []
for tur in sorted(turler):
    kokler = sorted(turler[tur])
    parcalar = [kokler[i:i + SINIR] for i in range(0, len(kokler), SINIR)]
    for n, parca in enumerate(parcalar, 1):
        ad = tur + ("-" + str(n) if len(parcalar) > 1 else "")
        kopru = KOPRU.get(tur)
        k = {"kume": "tr/" + ad, "tur": tur, "ozellikler": {kopru or tur: 2}, "kopru": kopru, "satir_siniri": SINIR, "kokler": parca}
        (BURASI / ("kume-" + ad + ".json")).write_text(json.dumps(k, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
        ozet.append((ad, len(parca), kopru))
for ad, n, kopru in ozet:
    print(ad, n, kopru or "-")
print("küme:", len(ozet), "kök:", sum(n for _, n, _ in ozet))
