"""Kurucu (yalnız üretimde çalışır; beceri değildir): TRmorph kaynağından veri/ dosyalarını üretir.

Kullanım: python3 kur.py <TRmorph klonunun yolu>
Kaynak: https://github.com/coltekin/TRmorph (MIT), commit veri/KAYNAK.md içinde.
Yaptığı: Makefile'daki gibi `gcc -E -traditional -P -w -x c` ile options.h-default seçenekleriyle ön işler
(geçici kopyada), analyzer.cpp.lexc'yi ayrıştırır ve iki dosya yazar:
  veri/kokler.tsv   Root sözlüğünün kayıtları: üst <TAB> alt <TAB> sonraki sözlük
  veri/ekler.json   diğer sözlükler: ad -> [[üst, alt, sonraki], ...] ve çok karakterli simgeler
Hiçbir kayıt eklenmez, çıkarılmaz, düzeltilmez.
"""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

BURASI = Path(__file__).resolve().parent


def on_isle(kaynak):
    gecici = Path(tempfile.mkdtemp()) / "tr"
    shutil.copytree(kaynak, gecici, ignore=shutil.ignore_patterns(".git"))
    shutil.copy(gecici / "options.h-default", gecici / "options.h")
    for ad in ("morph", "number", "exceptions", "url", "analyzer"):
        subprocess.run(["gcc", "-E", "-traditional", "-P", "-w", "-x", "c", "-o", f"{ad}.cpp.lexc", f"{ad}.lexc"],
                       cwd=gecici, check=True)
    return (gecici / "analyzer.cpp.lexc").read_text(encoding="utf-8")


def parcala(satir):
    """lexc satırı -> kaçışları çözülmüş birimler: ("s", metin) düz, ("k", karakter) kaçışlı, ("b",) boşluk."""
    birimler, i = [], 0
    while i < len(satir):
        c = satir[i]
        if c == "!":
            break
        if c == "%":
            birimler.append(("k", satir[i + 1]))
            i += 2
        elif c.isspace():
            if birimler and birimler[-1] != ("b",):
                birimler.append(("b",))
            i += 1
        else:
            birimler.append(("s", c))
            i += 1
    return birimler


def ayristir(metin):
    cok, sozlukler, simdi, mod, tampon, atlanan = [], {}, None, None, [], []
    for satir in metin.splitlines():
        birimler = parcala(satir)
        duz = "".join(b[1] if b[0] != "b" else " " for b in birimler).strip()
        if not duz:
            continue
        if duz.startswith("Multichar_Symbols"):
            mod, duz = "cok", duz[len("Multichar_Symbols"):]
        elif duz.startswith("LEXICON "):
            mod, simdi = "sozluk", duz.split()[1]
            sozlukler.setdefault(simdi, [])
            kalan = duz.split(None, 2)[2:]   # başlıkla aynı satırdaki kayıt ("LEXICON ENDLEX #;")
            if not kalan:
                continue
            birimler = parcala(kalan[0])
        if mod == "cok":
            cok += duz.split()
            continue
        tampon += birimler + [("b",)]
        while ("s", ";") in tampon:
            k = tampon.index(("s", ";"))
            kayit, tampon = tampon[:k], tampon[k + 1:]
            alanlar, alan = [], []
            for b in kayit:
                if b == ("b",):
                    if alan:
                        alanlar.append(alan)
                    alan = []
                else:
                    alan.append(b)
            if alan:
                alanlar.append(alan)
            if not alanlar:
                continue
            sonraki = "".join(b[1] for b in alanlar[-1])
            govde = [b for a in alanlar[:-1] for b in a]   # boşluk içeren gövde yok sayılır (aşağıda sayılır)
            if alanlar[0][0] == ("s", "<"):   # düzenli ifadeli kayıt (lexc "< ... >"): alınmaz, sayılır
                atlanan.append("".join(b[1] if b[0] != "b" else " " for b in kayit).strip())
                continue
            if len(alanlar) > 2:
                raise SystemExit("bosluklu kayit: " + satir)
            if ("s", ":") in govde:
                k = govde.index(("s", ":"))
                ust, alt = govde[:k], govde[k + 1:]
            else:
                ust = alt = govde
            metne = lambda bs: "".join("" if b == ("s", "0") else b[1] for b in bs)
            sozlukler[simdi].append([metne(ust), metne(alt), sonraki])
    return sorted(set(cok), key=lambda s: (-len(s), s)), sozlukler, atlanan


if __name__ == "__main__":
    cok, sozlukler, atlanan = ayristir(on_isle(Path(sys.argv[1])))
    veri = BURASI / "veri"
    kok = sozlukler.pop("Root")
    (veri / "kokler.tsv").write_text("".join("\t".join(k) + "\n" for k in kok), encoding="utf-8")
    # Kök dizini (söz kurma için): kökün küçük harfli sözlük yazımı <TAB> üst <TAB> alt <TAB> sonraki sözlük.
    # Yazım, leibniz-ayir'daki _kok_yaz ile hesaplanır; üstünde etiket taşıyan kayıtlarda etiketten önceki bölüm alınır.
    import importlib.util
    spec = importlib.util.spec_from_file_location("ayir", BURASI / "beceriler" / "leibniz-ayir" / "perform.py")
    ayir = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ayir)
    simgele = ayir._yukle()["simgele"]
    kucuk = lambda s: s.replace("I", "ı").replace("İ", "i").lower()
    satirlar = []
    for ust, alt, sonraki in kok:
        k = ust.find("<")
        satirlar.append("\t".join([kucuk(ayir._kok_yaz(simgele(ust if k < 0 else ust[:k]))), ust, alt, sonraki]) + "\n")
    (veri / "kok-dizini.tsv").write_text("".join(satirlar), encoding="utf-8")
    (veri / "ekler.json").write_text(json.dumps({"cok_karakterli": cok, "sozlukler": sozlukler}, ensure_ascii=False,
                                                sort_keys=True, separators=(",", ":")) + "\n", encoding="utf-8")
    print(len(kok), "kök kaydı;", len(sozlukler), "sözlük;", sum(map(len, sozlukler.values())), "ek kaydı;", len(cok), "simge;",
          len(atlanan), "düzenli ifadeli kayıt alınmadı")
    (veri / "alinmayan.txt").write_text("".join(a + "\n" for a in atlanan), encoding="utf-8")
