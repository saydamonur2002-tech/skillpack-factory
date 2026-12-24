"""Eğitim adımı 1: kademe kademe söz sınaması (Leibniz ayırıcı, MEB öğrenme çıktıları üzerinde).

Kullanım (chain/ içinden): python3 egitim/adim.py
Kaynak: egitim/kaynak/tymm/ (MEB TYMM öğrenme çıktıları ve süreç bileşenleri, 5-6-7. sınıf; KAYNAK.md).
Yaptığı: kademeleri küçükten büyüğe işler. Her kademede öğrenme çıktısı tümcelerinin sözlerini çıkarır, önceki
kademelerde görülmemiş (yeni) sözleri bulur ve her sözü leibniz-ayir'a verir: kök ve ek ayrıldıysa "ayrılan",
ayrılamadıysa "bilmiyorum". Hiçbir söz düzeltilmez, tahmin edilmez; bilinmeyen sözler dosyaya yazılır.
Bu adım yalnız sınar ve sayar; arşive ya da veriye bir şey yazmaz (öğretmek ustanın işidir).

Söz sınırı kuralı: tümce boşluktan ve "/" işaretinden bölünür; baştaki ve sondaki noktalama atılır; rakam içeren
ve harf içermeyen parçalar söz sayılmaz. Büyük-küçük harf yazıldığı gibi kalır. Kaynak dosyaların bir bölümünde harfler
ayrık yazılmıştır (c + alt çengel imi = ç); bunlar birleşik biçime (Unicode NFC) getirilir, harf değişmez.
"""
import json
import re
import sys
import unicodedata
from pathlib import Path

BURASI = Path(__file__).resolve().parent
sys.path.insert(0, str(BURASI.parent))
from leibniz import zincir  # noqa: E402

CIKTI = re.compile(r"^(?:- )?\*\*([A-ZÇĞİÖŞÜ]+\.[^*]*?)\.?\*\* (.+)$")
SUREC = re.compile(r"^- ([a-zçğıöşü]{1,2})\) (.+)$")
KIRP = ".,;:!?()[]{}\"“”‘’'«»…·–—-*"


def tumceler():
    """[{kademe, ders, kod, tumce}], dosya ve satır sırasıyla. kod: öğrenme çıktısı kodu (+ süreç bileşeni harfi)."""
    sonuc = []
    for dosya in sorted((BURASI / "kaynak" / "tymm").glob("*-sinif-*.md")):
        kademe, ders = int(dosya.name[0]), dosya.stem.split("-sinif-")[1]
        kod = None
        for satir in dosya.read_text(encoding="utf-8").splitlines():
            m = CIKTI.match(satir)
            if m:
                kod = m.group(1)
                sonuc.append({"kademe": kademe, "ders": ders, "kod": kod, "tumce": m.group(2).strip()})
                continue
            m = SUREC.match(satir)
            if m and kod:
                sonuc.append({"kademe": kademe, "ders": ders, "kod": kod + "." + m.group(1), "tumce": m.group(2).strip()})
    return sonuc


def sozler(tumce):
    cikan = []
    for parca in re.split(r"[\s/]+", unicodedata.normalize("NFC", tumce)):
        parca = parca.strip(KIRP)
        if parca and not any(c.isdigit() for c in parca) and any(c.isalpha() for c in parca):
            cikan.append(parca)
    return cikan


def ayristir(ayir, soz, ilk):
    """Sözün ayrışımları. Usta (23 Aralık 2026): "başlangıc büyük harf gerisi küçük" — tümcenin ilk sözündeki büyük
    harf yalnız tümce başıdır; söz ilk harfi küçültülerek okunur. Sonraki sözler yazıldığı gibi okunur (büyük harfli
    söz özel addır). İlk söz küçük harfle hiç ayrılamıyorsa yazıldığı gibi okunur (tümce başındaki özel ad:
    "Allah’ın …"); bu son kural Claude'un eklemesidir."""
    def oku(s):
        try:
            return ayir({"soz": s}).get("ayrisimlar", [])
        except (ValueError, OverflowError):
            return []
    if ilk and soz[:1] != soz[:1].replace("I", "ı").replace("İ", "i").lower():
        kucuk = soz[:1].replace("I", "ı").replace("İ", "i").lower() + soz[1:]
        return oku(kucuk) or oku(soz)
    return oku(soz)


def kos():
    ayir = zincir.beceri("leibniz-ayir").perform
    veri, gorulen, ozet = tumceler(), set(), []
    (BURASI / "sonuc").mkdir(exist_ok=True)
    for kademe in sorted({t["kademe"] for t in veri}):
        secili = [t for t in veri if t["kademe"] == kademe]
        hepsi = {}
        for t in secili:
            for s in sozler(t["tumce"]):
                hepsi.setdefault(s, t["ders"])
        yeni = [s for s in hepsi if s not in gorulen]
        ayrilan, tek_kok, bilinmeyen = 0, 0, []
        for s in yeni:
            try:
                r = ayir({"soz": s})
            except (ValueError, OverflowError):
                r = {"durum": "bilmiyorum"}
            if r["durum"] == "tamam":
                ayrilan += 1
                tek_kok += len({a["kok"] for a in r["ayrisimlar"]}) == 1
            else:
                bilinmeyen.append({"soz": s, "ders": hepsi[s]})
        gorulen.update(hepsi)
        kayit = {"kademe": kademe, "dersler": sorted({t["ders"] for t in secili}), "tumce": len(secili),
                 "soz": len(hepsi), "yeni_soz": len(yeni), "ayrilan": ayrilan, "tek_koklu": tek_kok,
                 "bilmiyorum": len(bilinmeyen)}
        ozet.append(kayit)
        (BURASI / "sonuc" / f"kademe-{kademe}.json").write_text(
            json.dumps(dict(kayit, bilmiyorum_sozler=sorted(bilinmeyen, key=lambda b: b["soz"])), ensure_ascii=False,
                       indent=1) + "\n", encoding="utf-8")
        print(kayit, flush=True)
    (BURASI / "sonuc" / "ozet.json").write_text(json.dumps(ozet, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return ozet


if __name__ == "__main__":
    kos()
