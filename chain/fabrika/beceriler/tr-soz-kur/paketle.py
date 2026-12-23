"""tr-soz-kur paket kurucusu. Fabrika üreticisi (fabrika/uret.py) DEĞİŞTİRİLMEDEN kullanılır; üreticinin kurduğu
özgün paketin üstüne bu paketin kaynak ve veri kayıtları eklenir (usta: "ek yapma" — fabrikaya ek yapılmadı).

Kullanım (chain/ içinden):
    python fabrika/beceriler/tr-soz-kur/paketle.py            catalog/tr-soz-kur-0.1.0.zip yazar
    python fabrika/beceriler/tr-soz-kur/paketle.py --denetle  yeniden kurar, kayıtlı arşivle bayt bayt karşılaştırır

Eklenenler (standart §2-§4):
  assets/            çalışma verisi: ekler.json, kok-dizini.tsv (leibniz/kur.py ile TRmorph'tan türetilmiş)
  references/upstream/  TRmorph dosyalarının değiştirilmemiş kopyası (kaynak kanıtı)
  licenses/TRmorph-LICENSE  kaynağın MIT lisans metni
  manifest: implementation.kind = upstream_adapted, source (depo, commit, dosya özetleri), license.components
  NOTICE, LICENSE, SOURCE.md: üçüncü taraf malzemeyi ve uyarlamayı anlatacak biçimde
"""
import hashlib
import json
import sys
from pathlib import Path

BURASI = Path(__file__).resolve().parent
CHAIN = BURASI.parent.parent.parent
sys.path.insert(0, str(CHAIN))
sys.path.insert(0, str(CHAIN / "fabrika"))
import uret  # noqa: E402

AD = "tr-soz-kur"
COMMIT = "fbceb1133fbdc51bd63693d448b7cb75672e2256"
KANIT = CHAIN / "fabrika" / "kaynaklar" / ("trmorph-" + COMMIT)
VARLIKLAR = {"assets/ekler.json": "leibniz/veri/ekler.json", "assets/kok-dizini.tsv": "leibniz/veri/kok-dizini.tsv"}
BILDIRIM = ("TRmorph (MIT), Copyright (c) 2011-2015 Çağrı Çöltekin: kök sözlüğü ve ek sırası assets/ altında türetilmiş "
            "veri olarak, kaynak dosyaları references/upstream/ altında değiştirilmeden; lisans metni "
            "licenses/TRmorph-LICENSE. Ses kuralları (morph-phon.xfst) tool/main.py içinde Python'a aktarılmıştır "
            "(değiştirilmiş uyarlama).")
SOURCE_MD = f"""# Kaynak

Uyarlanmış Skillpack uygulaması (`upstream_adapted`). Çalışan sembol: perform, tool/main.py.

Upstream: https://github.com/coltekin/TRmorph commit `{COMMIT}` (MIT), giriş `analyzer.xfst`, sembol `analyzer`.
Kaynak, sonlu durum dilinde (lexc/xfst) yazılmış bir Türkçe biçimbilim çözümleyicisidir ve çalışması için foma
gerekir. Bu paket foma kullanmaz; kaynağı şöyle uyarlar:

| Kaynak | Pakette | Nasıl |
| --- | --- | --- |
| `analyzer.lexc`, `morph.lexc`, `number.lexc`, `exceptions.lexc`, `url.lexc`, `multi-char.lexc`, `lexicon/*`, `options.h-default` | `assets/ekler.json`, `assets/kok-dizini.tsv` | Kaynağın Makefile'ındaki ön işleme (`gcc -E -traditional -P -w -x c`, `options.h-default` seçenekleriyle) ve lexc ayrıştırması; kayıt eklenmedi, çıkarılmadı. Kök dizinindeki ilk sütun kökün küçük harfli sözlük yazımıdır. 32 düzenli ifadeli kayıt (tek harf, rakam) alınmadı. |
| `morph-phon.xfst` | `tool/main.py` içindeki ses kuralları | Elle Python'a aktarıldı. Aktarılmayanlar: sayı ve Roma rakamı yazımı, m'li ikileme, isteğe bağlı kurallar (çift olumsuz, `bura` → `bur`, `koy` → `kon`), tümü büyük harf yazımı. |
| `analyzer.xfst` (çözümleme yönü) | `perform` (üretim yönü) | Aynı sözlük ve aynı kurallar etiket dizisinden yazılışa doğru yürütülür. |

Kasıtlı farklar: (1) Kaynak kesme imini seçenek olarak üç biçimde üretir; paket Türkçe yazım kuralını uygular
(özel ada gelen çekim eki kesmeli; cins ada gelen ek ve özel ada gelen yapım eki kesmesiz). (2) Büyük harf ve düzeltme imi seçenekleri üretilmez; taban
yazılış verilir. (3) Birden çok yazılış çıkarsa biri seçilmez (`cok-bicim`).

Doğruluk referansı: kaynak sembolü burada çalıştırılamadığı için **doğrudan kaynak kıyası yapılamadı** (foma yok).
Başarı vektörlerinin beklenenleri, kaynağın yazarının yayımladığı test çiftlerinden (`references/upstream/test/*.test`)
beceri koşusundan önce elle alındı: [beklenen sonuçlar](references/expected-results.md). Paket dışı ölçüm: aynı test
dosyalarındaki 744 söz çiftinin 545'inde üretilen yazılış kaynağınkiyle aynıdır; tutmayan 199 çiftin 167'si kaynağın
bu commit'teki sözlüğünde bulunmayan eski etiketleri (`<pass><V>`, eksiz `<3p>`) kullanan testlerdir.

Yeniden kurma: `python leibniz/kur.py <TRmorph klonu>` (veri), `python fabrika/beceriler/tr-soz-kur/paketle.py` (paket).
"""


def kur():
    t, uyeler = uret.files(AD)
    out = {k[len(AD) + 1:]: v for k, v in uyeler.items()}
    manifest = json.loads(out.pop("manifest.json"))
    kayitlar = []
    for dosya in sorted(p for p in KANIT.rglob("*") if p.is_file()):
        goreli = dosya.relative_to(KANIT).as_posix()
        veri = dosya.read_bytes()
        if goreli == "LICENSE":
            yol, rol = "licenses/TRmorph-LICENSE", "license"
        else:
            yol = "references/upstream/" + goreli
            rol = "test" if goreli.startswith("test/") else "data" if goreli.startswith("lexicon/") or goreli == "options.h-default" else "code"
        out[yol] = veri
        kayitlar.append({"package_path": yol, "role": rol, "sha256": hashlib.sha256(veri).hexdigest(), "upstream_path": goreli})
    for yol, kaynak in VARLIKLAR.items():
        out[yol] = (CHAIN / kaynak).read_bytes()
    manifest["implementation"] = {"kind": "upstream_adapted", "path": "tool/main.py", "symbol": "perform"}
    manifest["source"] = {"repository": "https://github.com/coltekin/TRmorph", "commit": COMMIT, "entry_path": "analyzer.xfst",
                          "symbol": "analyzer", "files": sorted(kayitlar, key=lambda k: k["package_path"])}
    manifest["license"]["components"].append({
        "declared_expression": "MIT", "effective_spdx": ["MIT"], "id": "trmorph", "scope": "skill",
        "paths": sorted(list(VARLIKLAR) + [k["package_path"] for k in kayitlar if k["role"] != "license"]),
        "texts": ["licenses/TRmorph-LICENSE"]})
    manifest["license"]["components"].sort(key=lambda c: c["id"])
    out["NOTICE"] = ("Skillpack contributors · MIT\n" + BILDIRIM + "\nOrtam bileşenleri (jsonschema, rfc8785 ve "
                     "bağımlılıkları) künyenin license.components alanında.\n").encode("utf-8")
    out["LICENSE"] = (uret.LICENSE + "\nÜçüncü taraf lisansları: licenses/ dizini ve NOTICE.\n").encode("utf-8")
    out["SOURCE.md"] = SOURCE_MD.encode("utf-8")
    manifest["files_sha256"] = {k: hashlib.sha256(v).hexdigest() for k, v in sorted(out.items())}
    out["manifest.json"] = uret.jfile(manifest)
    return t, uret.write_archive({f"{AD}/{k}": v for k, v in out.items()})


if __name__ == "__main__":
    t, arsiv = kur()
    hedef = uret.CATALOG / f"{AD}-{t.SURUM}.zip"
    ozet = hashlib.sha256(arsiv).hexdigest()
    if "--denetle" in sys.argv:
        ayni = hedef.is_file() and hedef.read_bytes() == arsiv
        print("aynı" if ayni else "FARKLI", ozet)
        sys.exit(0 if ayni else 1)
    hedef.write_bytes(arsiv)
    print(hedef.name, len(arsiv), "bayt", ozet)
