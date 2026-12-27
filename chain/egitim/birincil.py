"""Birincil kaynak ve açık kitaplar (usta, 23-24 Aralık 2026: "Anti-JEPA eğitimi birincil kaynaktan yapılmalı. Ve
gündelik durumlar için açık kitaplar gerekli." / "Masal/efsane/hiakayw/mit/tiyatro/felsefe de/şiir/musiki ....").

Kaynak: Türkçe Vikikaynak (tr.wikisource.org): yapıtların kendi metinleri (birincil), kamu malı ya da CC BY-SA.
Üçüncül sayfalar (konu anlatımı, ders notu siteleri) bu yolda kullanılmaz.

    python3 egitim/birincil.py liste          türlerin kategori sayfalarından yapıt başlıklarını toplar
                                              -> egitim/kaynak/birincil/kaynaklar.json (başlık, tür, adres)
    python3 egitim/birincil.py indir [n]      listedeki sayfaların ham metnini indirir (tür başına en çok n; yoksa hepsi)
                                              -> egitim/arsiv/yerel/birincil/<tür>/<özet>.txt  (DEPOYA KONMAZ)
                                              ve kaynaklar.json içine her sayfanın sha256 özeti ile tümce sayısını yazar
    python3 egitim/birincil.py kur            indirilen metinlerden data arşivini kurar (kayıt halinde, depoda)
                                              -> egitim/arsiv/data/<tür>.json

Kurallar: istekler arasında en az 3 saniye; site 429 (çok istek) derse söylediği süre kadar beklenir (arayuz/net.py);
başlık kategori listesinde yazdığı gibi sorulur; metin değiştirilmez, yalnız viki yazım imleri atılır (net.duz).
Ham sayfa metni depoya konmaz (yerelde durur); depoya kayıtlar (data arşivi), adres listesi ve özetler konur.
Vikikaynak metinleri kamu malı ya da CC BY-SA olduğu için kayıt olarak depoda tutulabilir (arsiv/data/KAYNAK.md).
"""
import hashlib
import html
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

BURASI = Path(__file__).resolve().parent
sys.path.insert(0, str(BURASI.parent))
from arayuz import net          # noqa: E402
from egitim import kaynakca     # noqa: E402

LISTE = BURASI / "kaynak" / "birincil" / "kaynaklar.json"
YEREL = BURASI / "arsiv" / "yerel" / "birincil"
DATA = BURASI / "arsiv" / "data"      # depodaki data arşivi: tür başına bir kayıt dosyası
SITE = "https://tr.wikisource.org/wiki/"
BEKLE = 3
# ustanın saydığı türler -> Vikikaynak kategorileri (24 Aralık 2026'da var olduğu görülenler)
TURLER = {"felsefe": ["Felsefe"], "masal": ["Masallar"], "efsane": ["Efsaneler"], "hikâye": ["Hikâyeler"],
          "mit": ["Mitoloji", "Destanlar"], "tiyatro": ["Tiyatro"], "musiki": ["Türküler"], "şiir": ["Şiirler"],
          # usta (24 Aralık 2026): "arşive iktisat/ekonomi kat … iktşsat metinlerini ekle"
          "iktisat": ["Ekonomi", "İktisat", "Ekonomiden bahseden eserler"]}
DERINLIK = 2      # alt kategorilere en çok bu kadar inilir


def _html(baslik):
    istek = urllib.request.Request(SITE + urllib.parse.quote(baslik.replace(" ", "_"), safe=":"),
                                   headers={"User-Agent": "arayuz-ulak/0.1 (generic client)"})
    for deneme in range(3):
        try:
            with urllib.request.urlopen(istek, timeout=25) as y:
                return y.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as h:
            if h.code == 429 and deneme < 2:
                time.sleep(min(30, int(h.headers.get("Retry-After", "10") or 10)) + 1)
                continue
            return None
        except (urllib.error.URLError, OSError):
            return None


def _uyeler(kategori):
    """Kategori sayfası -> (yapıt başlıkları, alt kategori adları). Yalnız ilk liste sayfası okunur (en çok 200)."""
    s = _html("Kategori:" + kategori)
    if s is None:
        return None, []
    alt = [html.unescape(a) for a in re.findall(r'href="/wiki/Kategori:[^"]*" title="Kategori:([^"]*)"', s.split('id="mw-pages"')[0])
           if 'id="mw-subcategories"' in s]
    i = s.find('id="mw-pages"')
    sayfalar = [html.unescape(t) for t in re.findall(r'<li><a href="/wiki/[^"]*" title="([^"]*)"', s[i:])] if i >= 0 else []
    return [t for t in sayfalar if ":" not in t], sorted(set(alt))


def liste():
    """Tür tür toplar; her tür bitince dosyaya yazar. Dosyada zaten bulunan tür yeniden taranmaz (kaldığı yerden sürer)."""
    kayitlar = json.loads(LISTE.read_text(encoding="utf-8")) if LISTE.is_file() else []
    gorulen = {k["baslik"] for k in kayitlar}
    LISTE.parent.mkdir(parents=True, exist_ok=True)
    for tur, kategoriler in TURLER.items():
        if any(k["tur"] == tur for k in kayitlar):
            print(tur, "listede var, atlandı", flush=True)
            continue
        sira = [(k, 0) for k in kategoriler]
        bakilan = set()
        while sira:
            kategori, d = sira.pop(0)
            if kategori in bakilan:
                continue
            bakilan.add(kategori)
            time.sleep(BEKLE)
            sayfalar, alt = _uyeler(kategori)
            if sayfalar is None:
                print("  okunamadı:", kategori, flush=True)
                continue
            for baslik in sayfalar:
                if baslik not in gorulen:
                    gorulen.add(baslik)
                    kayitlar.append({"tur": tur, "kategori": kategori, "baslik": baslik,
                                     "adres": SITE + urllib.parse.quote(baslik.replace(" ", "_"), safe="")})
            if d < DERINLIK:
                sira += [(a, d + 1) for a in alt]
        LISTE.write_text(json.dumps(kayitlar, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(tur, sum(1 for k in kayitlar if k["tur"] == tur), "yapıt;", len(bakilan), "kategori", flush=True)
    print("toplam", len(kayitlar), "->", LISTE.name, flush=True)


def indir(en_cok=None):
    kayitlar = json.loads(LISTE.read_text(encoding="utf-8"))
    sayac = {}
    for k in kayitlar:
        hedef = YEREL / k["tur"] / (hashlib.sha256(k["baslik"].encode("utf-8")).hexdigest()[:16] + ".txt")
        if hedef.is_file():
            sayac[k["tur"]] = sayac.get(k["tur"], 0) + 1
            continue
        if en_cok and sayac.get(k["tur"], 0) >= en_cok:
            continue
        time.sleep(BEKLE)
        try:
            metin = net.cek(k["baslik"].replace(" ", "_"), adres="https://tr.wikisource.org/wiki/{}?action=raw")
        except net.NetYok:
            print("  erişilemedi:", k["baslik"])
            continue
        if not metin:
            k["durum"] = "metin yok"
            continue
        hedef.parent.mkdir(parents=True, exist_ok=True)
        hedef.write_text(metin, encoding="utf-8")
        k.update(durum="indirildi", sha256=hashlib.sha256(metin.encode("utf-8")).hexdigest(),
                 tumce=len(kaynakca.tumcelere_bol(metin)))
        sayac[k["tur"]] = sayac.get(k["tur"], 0) + 1
        if sum(sayac.values()) % 25 == 0:      # ara ara yaz: işlem kesilirse indirilenlerin kaydı kalır
            LISTE.write_text(json.dumps(kayitlar, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            print("  ...", sayac, flush=True)
    LISTE.write_text(json.dumps(kayitlar, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("indirilen:", sayac, flush=True)


def kur(yalniz=None):
    """İndirilen metinlerden data arşivini kurar (yalniz verilirse yalnız o tür): tür başına bir kayıt dosyası, depoda (egitim/arsiv/data/<tür>.json).
    Usta (24 Aralık 2026): "Benim repomda=>geniş data arşivi yap.=>oradan datayı alabilsin kayıtlarda". Kayıt biçimi
    kaynakça kaydıdır (egitim/kaynakca.py); her kayıt yapıtın başlığını ve adresini de taşır."""
    kayitlar = json.loads(LISTE.read_text(encoding="utf-8"))
    DATA.mkdir(parents=True, exist_ok=True)
    for tur in TURLER:
        if yalniz and tur != yalniz:
            continue
        tumceler, kunye = [], {}
        for n, k in enumerate(kayitlar, 1):
            yol = YEREL / k["tur"] / (hashlib.sha256(k["baslik"].encode("utf-8")).hexdigest()[:16] + ".txt")
            if k["tur"] == tur and yol.is_file():
                kunye[str(n)] = {"baslik": k["baslik"], "adres": k["adres"]}
                for m, t in enumerate(kaynakca.tumcelere_bol(yol.read_text(encoding="utf-8")), 1):
                    tumceler.append({"kademe": "", "ders": tur, "kod": "vikikaynak:%d.%d" % (n, m), "tumce": t})
        if not tumceler:
            continue
        veri = kaynakca.kur(tumceler, "birincil")
        (DATA / (tur + ".json")).write_text(json.dumps({
            "aciklama": "Birincil kaynak: Türkçe Vikikaynak yapıtları, tür: " + tur + ". Lisans ve kaynak: KAYNAK.md.",
            "yapitlar": kunye, "tumceler": veri}, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
        print(tur, len(kunye), "yapıt;", len(veri), "tümce;", sum(1 for v in veri if v["kurulan"]), "kurulabildi", flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "liste":
        liste()
    elif sys.argv[1] == "indir":
        indir(int(sys.argv[2]) if len(sys.argv) > 2 else None)
    else:
        kur(sys.argv[2] if len(sys.argv) > 2 else None)
