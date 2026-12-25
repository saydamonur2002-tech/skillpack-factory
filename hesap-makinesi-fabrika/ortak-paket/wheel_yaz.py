"""ratpack_ortak wheel'ini belirlenimli yazar: derlenmiş libratpack.so, boş __init__.py ve lisans. Hesap kodu içermez."""
import base64
import hashlib
import sys
import zipfile
from pathlib import Path

AD, SURUM, ETIKET = "ratpack_ortak", "1.0.0", "py3-none-linux_x86_64"
so, lisans, cikti = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
bilgi = f"{AD}-{SURUM}.dist-info"
uyeler = {
    f"{AD}/__init__.py": b"",
    f"{AD}/libratpack.so": so.read_bytes(),
    f"{bilgi}/licenses/LICENSE": lisans.read_bytes(),
    f"{bilgi}/METADATA": (
        "Metadata-Version: 2.4\nName: ratpack-ortak\nVersion: 1.0.0\n"
        "Summary: Ratpack (src/CalcManager/Ratpack), github.com/microsoft/calculator commit "
        "e6b8a4e94b5a3e8c29d82372366b72fbf4bfdb5c; degistirilmemis kaynaktan derlenmis paylasimli kitaplik.\n"
        "License-Expression: MIT\nLicense-File: LICENSE\nRequires-Python: >=3.12\n").encode(),
    f"{bilgi}/WHEEL": f"Wheel-Version: 1.0\nGenerator: wheel_yaz\nRoot-Is-Purelib: false\nTag: {ETIKET}\n".encode(),
}
kayit = "".join(f"{ad},sha256={base64.urlsafe_b64encode(hashlib.sha256(v).digest()).rstrip(b'=').decode()},{len(v)}\n"
                for ad, v in sorted(uyeler.items())) + f"{bilgi}/RECORD,,\n"
uyeler[f"{bilgi}/RECORD"] = kayit.encode()
hedef = cikti / f"{AD}-{SURUM}-{ETIKET}.whl"
with zipfile.ZipFile(hedef, "w", zipfile.ZIP_DEFLATED) as z:
    for ad in sorted(uyeler):
        info = zipfile.ZipInfo(ad, date_time=(1980, 1, 1, 0, 0, 0))
        info.external_attr = (0o100755 if ad.endswith(".so") else 0o100644) << 16
        info.compress_type = zipfile.ZIP_DEFLATED
        z.writestr(info, uyeler[ad])
print(hedef.name, hashlib.sha256(hedef.read_bytes()).hexdigest())
