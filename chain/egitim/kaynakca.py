"""Kaynakça: eğitim tümceleri arşive kaynak olarak bağlanır (usta, 23 Aralık 2026: "arşivi" bağla; seçenek "1":
"Tümceleri arşive kaynak olarak koymak. Komuttaki sözler geçen eğitim tümceleri bulunur, Ulak onları parçalarından
kurup yazar.").

Her tümce için kayıt: {"kaynak", "kademe", "ders", "kod", "kokler", "kurulan", "ham", "soz_sayisi"}
  kokler   tümcedeki sözlerin kökleri (küçük harf). Bir sözün eşit adayları varsa hepsinin kökü yazılır (seçim yok).
  dizi     söz sırasıyla her sözün kökleri (sıra anlamı belirler: "Sembol1 + Sembol2 = Anlam1 / Sembol2 + Sembol1 =
           Anlam2"); konu sözleri tümcede komuttaki sırayla aranır
  kurulan  tümcenin parçalarından yeniden kurulmuş hali (arayuz/kopru.kur ile aynı kural: bir sözün bütün adayları
           aynı sözü veriyorsa söz bellidir) ya da null (kurulamadı). Ulak yalnız kurulabilmiş tümceyi yazar.
Söz kurma burada tr-soz-kur paketinin kodu süreç içinde çağrılarak yapılır (paketteki tool/main.py ile aynı iki
dosya: leibniz-ayir/perform.py + tr-soz-kur/perform.py); on binlerce söz için çalıştırıcıyı tek tek başlatmak
saatler sürer. Tümcenin kendi metni kayda yazılmaz; yalnız kurulan hali yazılır.

Dosyalar:
  egitim/arsiv/kaynakca.json            MEB öğretim programı tümceleri (kaynak/tymm, Apache-2.0); depoda durur
  egitim/arsiv/yerel/kaynakca-web.json  web sayfası tümceleri; DEPOYA KONMAZ (.gitignore): sayfa metni üçüncü
                                        kişilerindir. Adres listesinden (kaynak/web/kaynaklar.json) yeniden kurulur.

Kullanım (chain/ içinden):
    python3 egitim/kaynakca.py meb
    python3 egitim/kaynakca.py web <tumceler.jsonl>      (web.py'nin çıkardığı tümceler)
"""
import json
import multiprocessing
import sys
from pathlib import Path

BURASI = Path(__file__).resolve().parent
CHAIN = BURASI.parent
sys.path.insert(0, str(CHAIN))
from egitim import adim  # noqa: E402

MEB = BURASI / "arsiv" / "kaynakca.json"
WEB = BURASI / "arsiv" / "yerel" / "kaynakca-web.json"
ADAY_SINIRI = 8
_BUYUK = dict(zip("abcçdefgğhıijklmnoöprsştuüvyzîûâ", "ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZÎÛÂ"))
_IS = {}


def kucuk(s):
    return s.replace("I", "ı").replace("İ", "i").lower()


def _hazirla():
    if not _IS:
        from leibniz import zincir as kok_zinciri
        ayir_yolu = CHAIN / "leibniz" / "beceriler" / "leibniz-ayir" / "perform.py"
        kur_yolu = CHAIN / "fabrika" / "beceriler" / "tr-soz-kur" / "perform.py"
        g = {"__file__": str(ayir_yolu)}
        exec(compile("import json\nfrom pathlib import Path\n" + ayir_yolu.read_text(encoding="utf-8") + "\n" +
                     kur_yolu.read_text(encoding="utf-8"), "tr-soz-kur", "exec"), g)
        g["_TK_VERI"] = CHAIN / "leibniz" / "veri"
        _IS.update(ayir=kok_zinciri.beceri("leibniz-ayir").perform, kokses=kok_zinciri.beceri("kokses-ayir").perform,
                   kur=g["perform"])
    return _IS


def soz_kaydi(anahtar):
    """(söz, tümce başı mı) -> {"kokler": [...], "eylem": bütün adaylar eylem mi, "soz": kurulan söz | None}."""
    soz, ilk = anahtar
    b = _hazirla()
    ayrisimlar = adim.ayristir(b["ayir"], soz, ilk)
    if not ayrisimlar:
        return anahtar, {"kokler": [], "eylem": False, "soz": None}
    en_az = min(len(a["ekler"]) for a in ayrisimlar)
    adaylar = [a for a in ayrisimlar if len(a["ekler"]) == en_az]
    kayit = {"kokler": sorted({kucuk(a["kok"]) for a in adaylar}),
             "eylem": all(a["tur"].split(":")[0] == "V" for a in adaylar), "soz": None}
    if len(adaylar) > ADAY_SINIRI:
        return anahtar, kayit
    yazilislar = set()
    for a in adaylar:
        kok = kucuk(a["kok"])
        k = b["kokses"]({"kok": kok})
        parca = dict({"deginge": k["deginge"], "kokses": k["kokses"], "kalan": k["kalan"]} if k["durum"] == "tamam"
                     else {"deginge": "", "kokses": "", "kalan": kok}, tur=a["tur"], ekler=a["ekler"])
        try:
            r = b["kur"](parca)
        except ValueError:
            return anahtar, kayit
        if r["durum"] != "tamam":
            return anahtar, kayit
        yazilislar.add(r["soz"])
    if len(yazilislar) == 1:
        kayit["soz"] = yazilislar.pop()
    return anahtar, kayit


def kur(tumceler, kaynak):
    """[{kademe, ders, kod, tumce}] -> kaynakça kayıtları. Sözler dört süreçte bir kez işlenir."""
    sozluk, sirali = {}, []
    for t in tumceler:
        s = adim.sozler(t["tumce"])
        sirali.append([(soz, n == 0) for n, soz in enumerate(s)])
        for a in sirali[-1]:
            sozluk[a] = None
    if len(sozluk) < 400:      # az söz: süreç havuzu açmaya değmez (arayüzde data ile verilen kaynak)
        for anahtar in sorted(sozluk):
            sozluk[anahtar] = soz_kaydi(anahtar)[1]
    else:
        with multiprocessing.Pool(4) as havuz:
            for anahtar, kayit in havuz.imap_unordered(soz_kaydi, sorted(sozluk), chunksize=50):
                sozluk[anahtar] = kayit
    kayitlar = []
    for t, anahtarlar in zip(tumceler, sirali):
        if not anahtarlar:
            continue
        sozler = [sozluk[a] for a in anahtarlar]
        kurulan = ham = None
        if all(s["soz"] for s in sozler):
            # Sözler kurulur; sözlerin arasındaki imler (virgül, tırnak, ayraç) ve boşluklar kaynaktaki gibi kalır.
            # Kurulan söz kaynaktaki sözden yalnız harf büyüklüğüyle ayrılıyorsa kaynaktaki yazım korunur.
            metin, yer, parcalar = t["tumce"], 0, []
            for (kaynak_soz, _), s in zip(anahtarlar, sozler):
                i = metin.find(kaynak_soz, yer)
                ara = metin[yer:i] if i >= 0 else " "
                yer = i + len(kaynak_soz) if i >= 0 else yer
                parcalar.append((ara if parcalar else ara.lstrip()) + (
                    kaynak_soz if kucuk(s["soz"]) == kucuk(kaynak_soz) else s["soz"]))
            ham = "".join(parcalar)
            kurulan = _BUYUK.get(ham[0], ham[0]) + ham[1:] + metin[yer:].rstrip()
        kayitlar.append({"kaynak": kaynak, "kademe": str(t["kademe"]), "ders": t["ders"], "kod": t["kod"],
                         "kokler": sorted({k for s in sozler for k in s["kokler"]}), "kurulan": kurulan, "ham": ham,
                         "soz_sayisi": len(sozler), "dizi": [s["kokler"] for s in sozler]})
    return kayitlar


def tumcelere_bol(metin):
    """Düz yazı -> tümceler. Tümce sınırı: nokta, soru imi, ünlemden sonraki boşluk; rakamdan sonraki nokta (sıra
    sayısı: 18. yüzyıl) tümce bitirmez. Satır sonu tek başına tümce bitirmez: bir satır tümce bitiren imle (. ? ! : ;)
    bitmiyorsa ve sonraki satır küçük harfle başlıyorsa iki satır aynı tümcedir, birleştirilir (kitap ve ders notu
    sayfalarında tümce satır sonunda bölünür). Büyük harfle ya da imle başlayan satır yeni tümcedir (başlık, madde)."""
    import re
    satirlar = []
    for satir in (s.strip() for s in metin.splitlines()):
        if not satir:
            satirlar.append("")
        elif satirlar and satirlar[-1] and satirlar[-1][-1] not in ".?!:;" and satir[0].islower():
            satirlar[-1] += " " + satir
        else:
            satirlar.append(satir)
    return [t.strip() for satir in satirlar for t in re.split(r"(?<![0-9]\.)(?<=[.!?])\s+", satir) if t.strip()]


def metinden(metin, ad="data"):
    """Düz yazı -> kaynakça kayıtları (tümcelere_bol ile)."""
    return kur([{"kademe": "", "ders": "", "kod": ad + ":" + str(n), "tumce": t}
                for n, t in enumerate(tumcelere_bol(metin), 1)], ad)


def yaz(yol, kayitlar, aciklama):
    yol.parent.mkdir(parents=True, exist_ok=True)
    yol.write_text(json.dumps({"aciklama": aciklama, "tumceler": kayitlar}, ensure_ascii=False,
                              separators=(",", ":")) + "\n", encoding="utf-8")
    print(yol.name, len(kayitlar), "tümce;", sum(1 for k in kayitlar if k["kurulan"]), "kurulabildi")


DATA = BURASI / "arsiv" / "data"      # depodaki data arşivi (egitim/birincil.py kurar): tür başına bir kayıt dosyası


def yukle(yerel=True):
    """Hafızaya bağlı arşiv: MEB kayıtları, sonra data arşivindeki kayıtlar (dosya adı sırasıyla).
    Usta (24 Aralık 2026): "Anti-JEPA eğitimi birincil kaynaktan yapılmalı." / "Benim repomda=>geniş data arşivi
    yap.=>oradan datayı alabilsin kayıtlarda". Üçüncül web sayfalarından kurulan yerel kaynakça (kaynakca-web.json)
    hafızaya yüklenmez. yerel=False yalnız MEB kayıtlarını verir (sınamalar için sabit hafıza)."""
    kayitlar = json.loads(MEB.read_text(encoding="utf-8"))["tumceler"] if MEB.is_file() else []
    if yerel and DATA.is_dir():
        for yol in sorted(DATA.glob("*.json")):
            kayitlar += json.loads(yol.read_text(encoding="utf-8"))["tumceler"]
    return kayitlar


if __name__ == "__main__":
    if sys.argv[1] == "meb":
        yaz(MEB, kur(adim.tumceler(), "meb"), "MEB öğretim programı tümceleri (kaynak/tymm). Usta onaylı kayıt değildir.")
    else:
        satirlar = [json.loads(s) for s in Path(sys.argv[2]).read_text(encoding="utf-8").splitlines() if s.strip()]
        yaz(WEB, kur(satirlar, "web"), "Web sayfası tümceleri (kaynak/web/kaynaklar.json). Depoya konmaz.")
