"""Katalog paketlerinin ortak sarmalayıcısını yeniler (0.1.0 -> 0.1.1). F11 ile dört paket.

Yalnız tool/main.py'nin `import json` satırından sonraki ortak bölüm değişir; `perform` ve üstündeki
satırlar bayt bayt korunur. Yeni ortak bölüm = skillchain/sozlesme.py (aynen) + sarmalayici/ana.py.
Sürüm başvuruları (künye `version`, TEACHING.md kural sürümü, vektör kaynak başvuruları) 0.1.1 olur;
`files_sha256` yeniden hesaplanır. Arşiv §9.1 gibi yazılır: sıralı yollar, ZIP_STORED, 1980-01-01,
0100644, create_system 3. Yazıcı önce 0.1.0 dosyalarından 0.1.0 arşivini bayt bayt yeniden üretir;
üretemezse durur.

Kullanım (chain/ içinden):  python sarmalayici/yenile.py            # catalog/ içine yazar
                            python sarmalayici/yenile.py --denetle  # yeniden üretip karşılaştırır
"""
import hashlib
import io
import json
import sys
import zipfile
from pathlib import Path

CHAIN = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(CHAIN))
from skillchain.sozlesme import jcs  # noqa: E402

CATALOG = CHAIN / "catalog"
PACKAGES = ("sales-csv-read", "sales-monthly-total", "sales-xlsx-write", "csv-select-columns")  # F11: csv-select-columns
OLD, NEW = "0.1.0", "0.1.1"
MARKER = "\nimport json\n"


def read_archive(path):
    with zipfile.ZipFile(path) as z:
        return {info.filename: z.read(info) for info in z.infolist()}


def write_archive(members):
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_STORED) as z:
        for name in sorted(members):
            info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.external_attr = 0o100644 << 16
            info.create_system = 3
            z.writestr(info, members[name])
    return buffer.getvalue()


def shared_part():
    sozlesme = (CHAIN / "skillchain" / "sozlesme.py").read_text(encoding="utf-8")
    ana = (CHAIN / "sarmalayici" / "ana.py").read_text(encoding="utf-8")
    return sozlesme + "\n\n" + ana


def rebuild(name):
    old = read_archive(CATALOG / f"{name}-{OLD}.zip")
    if write_archive(old) != (CATALOG / f"{name}-{OLD}.zip").read_bytes():
        raise SystemExit(f"{name}: yazıcı {OLD} arşivini yeniden üretemedi")
    files = {key[len(name) + 1:]: value for key, value in old.items()}
    main = files["tool/main.py"].decode("utf-8")
    cut = main.index(MARKER) + 1
    files["tool/main.py"] = (main[:cut] + shared_part()).encode("utf-8")
    teaching = files["TEACHING.md"].decode("utf-8")
    if f"Kural sürümü `{OLD}`." not in teaching:
        raise SystemExit(f"{name}: TEACHING.md kural sürümü bulunamadı")
    files["TEACHING.md"] = teaching.replace(f"Kural sürümü `{OLD}`.", f"Kural sürümü `{NEW}`.").encode("utf-8")
    files["tests/vectors.json"] = files["tests/vectors.json"].replace(
        f"{name}@{OLD}:".encode(), f"{name}@{NEW}:".encode())
    manifest = json.loads(files.pop("manifest.json"))
    manifest["version"] = NEW
    manifest["files_sha256"] = {rel: hashlib.sha256(files[rel]).hexdigest() for rel in sorted(files)}
    files["manifest.json"] = jcs(manifest) + b"\n"
    return write_archive({f"{name}/{rel}": data for rel, data in files.items()})


def main(argv):
    check = argv[1:] == ["--denetle"]
    ok = True
    for name in PACKAGES:
        data = rebuild(name)
        if rebuild(name) != data:
            raise SystemExit(f"{name}: iki yapım farklı")
        target = CATALOG / f"{name}-{NEW}.zip"
        digest = hashlib.sha256(data).hexdigest()
        if check:
            same = target.exists() and target.read_bytes() == data
            ok = ok and same
            print(f"{name} {NEW} {digest} {'AYNI' if same else 'FARKLI'}")
        else:
            target.write_bytes(data)
            print(f"{name} {NEW} {digest}")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
