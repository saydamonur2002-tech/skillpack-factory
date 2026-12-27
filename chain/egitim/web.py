"""Eğitim kaynağı toplayıcı: üçüncü taraf ders notu sayfalarından tümce çıkarır (lise, TYT/AYT).

Kullanım (chain/ içinden):
  python3 egitim/web.py liste  <çalışma klasörü>          sayfa adreslerini toplar
  python3 egitim/web.py indir  <çalışma klasörü> [sınır]  sayfaları indirir, tümceleri çıkarır
Usta (23 Aralık 2026): "ogm den liseyi al. aynı zamanda tyt /ayt ve eski dönem ders notlarını kullan. bunu üçüncül
web sayfalarından al … bütün kitaplardan yabancı dil haric eğit."

Kurallar:
- Yalnız robots.txt dosyası erişime izin veren siteler; her istek arasında en az 1,5 saniye beklenir.
  sinavtime.com alınmaz: robots.txt Claude botlarını ve "ai-train"i yasaklıyor.
- Yabancı dil dersleri alınmaz (ingilizce, almanca …).
- Sayfaların metni depoya KONMAZ. Çalışma klasörü depo dışındadır; depoya yalnız kaynak listesi (adres, kademe,
  ders, metnin sha256 özeti, tümce sayısı) ve metinden türetilen sayılar girer.
- Tümce sınırı: nokta, ünlem, soru imi ya da satır sonu. 3-40 sözlük, harf ağırlıklı satırlar tümce sayılır.
"""
import hashlib
import html
import json
import re
import subprocess
import sys
import time
from pathlib import Path

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"
BEKLEME = 1.5
YABANCI = ("ingilizce", "almanca", "fransizca", "arapca", "yabanci", "english", "ydt")
SITELER = [
    {"ad": "tahtaapp", "kok": "https://www.tahtaapp.com",
     "dizinler": [("/blog/dersler/%d-sinif" % n, str(n)) for n in (9, 10, 11, 12)],
     "ders": r'href="(/blog/dersler/\d+-sinif/([a-z0-9-]+))"', "sayfa": r'href="(/blog/dersler/\d+-sinif-[a-z0-9-]+)"'},
    {"ad": "rehberpanda", "kok": "https://rehberpanda.com", "dizinler": [("/ders-notlari/yks/", "yks")],
     "ders": r'href="(/ders-notlari/yks/([a-z0-9-]+)/)"', "sayfa": r'href="(/ders-notlari/yks/[a-z0-9-]+/[a-z0-9-]+/)"'},
]
_son = [0.0]


def getir(adres):
    bekle = BEKLEME - (time.time() - _son[0])
    if bekle > 0:
        time.sleep(bekle)
    r = subprocess.run(["curl", "-sS", "-m", "40", "-L", "--compressed", "-A", UA, "-w", "\n%{http_code}", adres],
                       capture_output=True)
    _son[0] = time.time()
    govde, _, kod = r.stdout.decode("utf-8", "replace").rpartition("\n")
    return govde if kod == "200" else None


def liste(klasor):
    kayitlar, gorulen = [], set()
    for site in SITELER:
        for dizin, kademe in site["dizinler"]:
            sayfa = getir(site["kok"] + dizin)
            if sayfa is None:
                print("alınamadı:", site["kok"] + dizin)
                continue
            for yol, ders in sorted(set(re.findall(site["ders"], sayfa))):
                if any(y in ders for y in YABANCI):
                    continue
                ders_sayfasi = getir(site["kok"] + yol)
                if ders_sayfasi is None:
                    continue
                for s in sorted(set(re.findall(site["sayfa"], ders_sayfasi))):
                    if s.rstrip("/") == yol.rstrip("/") or s in gorulen or any(y in s for y in YABANCI):
                        continue
                    gorulen.add(s)
                    k = kademe
                    if kademe == "yks":
                        k = "ayt" if ders.endswith("-ayt") else "tyt"
                    kayitlar.append({"site": site["ad"], "adres": site["kok"] + s, "kademe": k, "ders": ders})
                print(site["ad"], kademe, ders, len(kayitlar), flush=True)
    (Path(klasor) / "liste.json").write_text(json.dumps(kayitlar, ensure_ascii=False, indent=0), encoding="utf-8")
    return kayitlar


def metin_cikar(sayfa):
    """Sayfanın gövde metni: betik, biçem, gezinme, başlık ve alt bölüm atılır; kalan yazı satır satır."""
    for etiket in ("script", "style", "nav", "header", "footer", "aside", "form", "noscript", "svg", "button"):
        sayfa = re.sub(r"<%s\b.*?</%s>" % (etiket, etiket), " ", sayfa, flags=re.S | re.I)
    m = re.search(r"<(article|main)\b.*?</\1>", sayfa, flags=re.S | re.I)
    govde = m.group(0) if m else sayfa
    govde = re.sub(r"</(p|li|h[1-6]|div|tr|td|th|br|section)>|<br\s*/?>", "\n", govde, flags=re.I)
    return html.unescape(re.sub(r"<[^>]+>", " ", govde))


def tumceler(metin):
    cikan = []
    for satir in metin.split("\n"):
        for t in re.split(r"(?<=[.!?])\s+", re.sub(r"\s+", " ", satir).strip()):
            sozler = t.split()
            harf = sum(c.isalpha() for c in t)
            if 3 <= len(sozler) <= 40 and harf >= 0.7 * len(t.replace(" ", "")):
                cikan.append(t)
    return list(dict.fromkeys(cikan))


def indir(klasor, sinir=None):
    klasor = Path(klasor)
    kayitlar = json.loads((klasor / "liste.json").read_text(encoding="utf-8"))
    sayac, cikti = {}, []
    with open(klasor / "tumceler.jsonl", "w", encoding="utf-8") as dosya:
        for k in kayitlar:
            anahtar = (k["kademe"], k["ders"])
            if sinir and sayac.get(anahtar, 0) >= sinir:
                continue
            sayfa = getir(k["adres"])
            if sayfa is None:
                continue
            metin = metin_cikar(sayfa)
            t = tumceler(metin)
            if not t:
                continue
            sayac[anahtar] = sayac.get(anahtar, 0) + 1
            for n, tumce in enumerate(t, 1):
                dosya.write(json.dumps({"kademe": k["kademe"], "ders": k["ders"], "kod": k["site"] + ":" + str(len(cikti) + 1) + "." + str(n),
                                        "tumce": tumce}, ensure_ascii=False) + "\n")
            cikti.append(dict(k, sha256=hashlib.sha256(metin.encode("utf-8")).hexdigest(), tumce=len(t)))
            if len(cikti) % 20 == 0:
                print(len(cikti), "sayfa", sum(c["tumce"] for c in cikti), "tümce", flush=True)
    (klasor / "kaynaklar.json").write_text(json.dumps(cikti, ensure_ascii=False, indent=0), encoding="utf-8")
    return cikti


ACIKDERS = "https://acikders.ankara.edu.tr"
# Ankara Üniversitesi Açık Ders Malzemeleri, Felsefe Bölümü (kategori 45) ve İlahiyat'ın mantık dersi. Yıl, ders
# kodunun ilk rakamıdır (FEL 131 -> 1. sınıf). İngilizce yürütülen PHI dersleri alınmaz (yabancı dil).
TEZLER = [   # açık erişimli kurumsal arşivlerdeki mantık tezleri: (kademe, ders, adres)
    ("yl", "mantik", "https://gcris.pau.edu.tr/bitstream/11499/2703/1/Ali%20Bilge%20%c3%96zt%c3%bcrk.%20pdf"),
]


def _pdf_metni(adres, gecici):
    time.sleep(BEKLEME)
    r = subprocess.run(["curl", "-sS", "-m", "90", "-L", "-A", UA, "-o", str(gecici), "-w", "%{http_code} %{content_type}", adres],
                       capture_output=True)
    if not r.stdout.decode().startswith("200") or "pdf" not in r.stdout.decode():
        return None
    metin = subprocess.run(["pdftotext", "-layout", str(gecici), "-"], capture_output=True).stdout.decode("utf-8", "replace")
    metin = re.sub(r"(\w)-\n\s*(\w)", r"\1\2", metin)            # satır sonu tiresi birleştirilir
    return re.sub(r"(?<![.!?:])\n(?!\n)", " ", metin)              # paragraf içi satır sonu boşluk olur


def universite(klasor, kaynak_siniri=14):
    """Açık ders sayfaları ve dosyaları ile tezlerden tümce çıkarır; <klasör>/uni.jsonl ve uni-kaynak.json yazar."""
    klasor = Path(klasor)
    kategori = getir(ACIKDERS + "/course/index.php?categoryid=45") or ""
    kurslar = {int(i): html.unescape(re.sub(r"<[^>]+>", "", a)).strip() for i, a in re.findall(
        r'href="https://acikders\.ankara\.edu\.tr/course/view\.php\?id=(\d+)"[^>]*>(.*?)</a>', kategori, flags=re.S)}
    kurslar[4838] = "İLH110 Mantık"
    tumce, kaynak = [], []

    def ekle(adres, kademe, ders, metin):
        t = tumceler(metin) if metin else []
        if t:
            kaynak.append({"site": "acikders.ankara" if "acikders" in adres else "tez", "adres": adres, "kademe": kademe,
                           "ders": ders, "sha256": hashlib.sha256(metin.encode("utf-8")).hexdigest(), "tumce": len(t)})
            tumce.extend({"kademe": kademe, "ders": ders, "kod": "uni:%d.%d" % (len(kaynak), n), "tumce": x}
                         for n, x in enumerate(t, 1))

    for kid, ad in sorted(kurslar.items()):
        m = re.match(r"(?i)\s*(FEL|İLH)\s*(\d)", ad)
        if not m:
            continue
        kademe = "uni" + m.group(2)
        ders = "mantik" if "mant" in ad.lower() else "felsefe"
        sayfa = getir(ACIKDERS + "/course/view.php?id=%d" % kid)
        if sayfa is None:
            continue
        adresler = sorted(set(re.findall(r'href="(https://acikders\.ankara\.edu\.tr/mod/(?:page|resource)/view\.php\?id=\d+)', sayfa)))
        for adres in adresler[:kaynak_siniri]:
            if "/mod/page/" in adres:
                s = getir(adres)
                ekle(adres, kademe, ders, metin_cikar(s) if s else None)
            else:
                ekle(adres, kademe, ders, _pdf_metni(adres, klasor / "d.bin"))
        print(ad, kademe, ders, len(kaynak), "kaynak", len(tumce), "tümce", flush=True)
    for kademe, ders, adres in TEZLER:
        ekle(adres, kademe, ders, _pdf_metni(adres, klasor / "d.bin"))
        print("tez", kademe, len(kaynak), "kaynak", len(tumce), "tümce", flush=True)
    (klasor / "uni.jsonl").write_text("".join(json.dumps(t, ensure_ascii=False) + "\n" for t in tumce), encoding="utf-8")
    (klasor / "uni-kaynak.json").write_text(json.dumps(kaynak, ensure_ascii=False, indent=0), encoding="utf-8")
    return kaynak


if __name__ == "__main__":
    if sys.argv[1] == "universite":
        print(len(universite(sys.argv[2])), "kaynak")
    elif sys.argv[1] == "liste":
        k = liste(sys.argv[2])
        print(len(k), "sayfa adresi")
    else:
        c = indir(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else None)
        print(len(c), "sayfa;", sum(x["tumce"] for x in c), "tümce")
