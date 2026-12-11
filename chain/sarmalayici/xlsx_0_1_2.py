"""sales-xlsx-write 0.1.1 -> 0.1.2: XLSX çıktısı her işletim sisteminde bayt bayt aynı.

Python'un ZIP yazıcısı merkez dizindeki "oluşturan sistem" alanına Windows'ta 0, Linux ve macOS'ta 3
yazar; XlsxWriter bu alanı değiştirmez. 0.1.2 `perform` çıktısındaki her merkez dizin kaydında bu alanı
3 (Unix) yapar. İçerik, sıkıştırma ve tarih alanları değişmez; Linux ve macOS'ta çıktı 0.1.1 ile aynıdır,
Windows'ta da artık aynıdır. Paketin geri kalanı yenile.py'nin kurallarıyla yazılır (§9.1 arşiv).

Kullanım (chain/ içinden):  python sarmalayici/xlsx_0_1_2.py            # catalog/ içine yazar
                            python sarmalayici/xlsx_0_1_2.py --denetle  # yeniden üretip karşılaştırır
"""
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import yenile  # noqa: E402

AD, ESKI, YENI = "sales-xlsx-write", "0.1.1", "0.1.2"

YARDIMCI = '''

def _unix_zip(veri):
    """ZIP merkez dizinindeki "oluşturan sistem" baytını 3 (Unix) yapar; Windows'ta da aynı çıktı."""
    b = bytearray(veri)
    son = b.rfind(b"PK\\x05\\x06")
    kayit, _, ofset = struct.unpack_from("<HII", b, son + 10)
    for _ in range(kayit):
        if b[ofset:ofset + 4] != b"PK\\x01\\x02":
            raise ValueError("merkez dizin bozuk")
        b[ofset + 5] = 3
        ad, ek, yorum = struct.unpack_from("<HHH", b, ofset + 28)
        ofset += 46 + ad + ek + yorum
    return bytes(b)
'''


def yap():
    eski = yenile.read_archive(yenile.CATALOG / f"{AD}-{ESKI}.zip")
    if yenile.write_archive(eski) != (yenile.CATALOG / f"{AD}-{ESKI}.zip").read_bytes():
        raise SystemExit(f"{AD}: yazıcı {ESKI} arşivini yeniden üretemedi")
    dosyalar = {k[len(AD) + 1:]: v for k, v in eski.items()}
    ana = dosyalar["tool/main.py"].decode("utf-8")
    for eski_metin, yeni_metin in (
            ("import base64\nimport io\n", "import base64\nimport io\nimport struct\n"),
            ("\n\ndef perform(request):", YARDIMCI + "\n\ndef perform(request):"),
            ('base64.b64encode(target.getvalue())', 'base64.b64encode(_unix_zip(target.getvalue()))')):
        if ana.count(eski_metin) != 1:
            raise SystemExit(f"{AD}: tool/main.py beklenen biçimde değil: {eski_metin!r}")
        ana = ana.replace(eski_metin, yeni_metin)
    dosyalar["tool/main.py"] = ana.encode("utf-8")
    ogretim = dosyalar["TEACHING.md"].decode("utf-8")
    if f"Kural sürümü `{ESKI}`." not in ogretim:
        raise SystemExit(f"{AD}: TEACHING.md kural sürümü bulunamadı")
    dosyalar["TEACHING.md"] = ogretim.replace(f"Kural sürümü `{ESKI}`.", f"Kural sürümü `{YENI}`.").encode("utf-8")
    dosyalar["tests/vectors.json"] = dosyalar["tests/vectors.json"].replace(
        f"{AD}@{ESKI}:".encode(), f"{AD}@{YENI}:".encode())
    kaynak = dosyalar["SOURCE.md"].decode("utf-8").rstrip("\n")
    dosyalar["SOURCE.md"] = (kaynak + "\n\n0.1.2: ZIP merkez dizinindeki \"oluşturan sistem\" alanı her işletim "
                             "sisteminde 3 (Unix) yazılır; aynı girdi Linux, macOS ve Windows'ta bayt bayt "
                             "aynı XLSX verir.\n").encode("utf-8")
    kunye = json.loads(dosyalar.pop("manifest.json"))
    kunye["version"] = YENI
    kunye["files_sha256"] = {rel: hashlib.sha256(dosyalar[rel]).hexdigest() for rel in sorted(dosyalar)}
    dosyalar["manifest.json"] = yenile.jcs(kunye) + b"\n"
    return yenile.write_archive({f"{AD}/{rel}": veri for rel, veri in dosyalar.items()})


def main(argv):
    veri = yap()
    if yap() != veri:
        raise SystemExit(f"{AD}: iki yapım farklı")
    hedef = yenile.CATALOG / f"{AD}-{YENI}.zip"
    ozet = hashlib.sha256(veri).hexdigest()
    if argv[1:] == ["--denetle"]:
        ayni = hedef.exists() and hedef.read_bytes() == veri
        print(f"{AD} {YENI} {ozet} {'AYNI' if ayni else 'FARKLI'}")
        return 0 if ayni else 1
    hedef.write_bytes(veri)
    print(f"{AD} {YENI} {ozet}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
