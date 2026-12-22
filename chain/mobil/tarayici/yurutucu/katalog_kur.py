"""Paket klasörlerinden yerel katalog kurar (tarifname: yerel katalog 211, çalıştırıcı adımı R1).

Kullanım: python3 -I katalog_kur.py <katalog klasörü> [--dokumu-yenile <paket klasörü>] <paket klasörü> ...

Her paket klasörü, künyesindeki (manifest.json) dosya dökümünde yazan dosyalarla ve künyenin kendisiyle ZIP
arşivine konur; arşivin kökü künyedeki addır. Dökümde olmayan dosya arşive girmez. Arşiv belirlenimlidir (sabit
tarih, sıralı adlar, sabit sıkıştırma düzeyi), aynı klasör hep aynı özeti verir. Paketin içeriği değişmez.

Dökümü dosyalarıyla tutmayan paket atlanır (çalıştırıcı onu zaten reddeder). --dokumu-yenile ile verilen klasör
için künyenin dosya dökümü arşive konurken dosyalardan yeniden hesaplanır; depodaki klasör değişmez. Bu yalnız
depodaki doğrulayıcı için kullanılır: künyesindeki tool/main.py özeti depodaki dosyayla tutmuyor (depoda başka
sürümü yok). Karar ustanındır; bu seçenek kaldırılırsa doğrulayıcı katalogdan düşer.

Katalog klasörüne dizin.json yazılır: künye özeti (manifest.json sha256) -> ad, sürüm, arşiv özeti, klasör adı.
Eşleştiricinin planı adımı künye özetiyle verir; yürütücü bu dizinden arşivi bulur, çalıştırıcı arşiv özetini
kendisi yeniden hesaplar. Katalogda önceden duran ZIP'ler de dizine girer.
"""

import hashlib
import io
import json
import sys
import zipfile
from pathlib import Path


def arsivle(klasor, yenile=False):
    kunye_bayt = (klasor / "manifest.json").read_bytes()
    kunye = json.loads(kunye_bayt)
    ad = kunye["name"]
    dosyalar = {g: (klasor / g).read_bytes() for g in kunye["files_sha256"]}
    tutmayan = sorted(g for g, v in dosyalar.items() if hashlib.sha256(v).hexdigest() != kunye["files_sha256"][g])
    if tutmayan and not yenile:
        raise ValueError("döküm tutmuyor: " + ", ".join(tutmayan))
    if tutmayan:
        for g in tutmayan:
            kunye["files_sha256"][g] = hashlib.sha256(dosyalar[g]).hexdigest()
        kunye_bayt = json.dumps(kunye, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
        print(f"döküm yenilendi: {klasor.name}: {', '.join(tutmayan)}")
    dosyalar["manifest.json"] = kunye_bayt
    tampon = io.BytesIO()
    with zipfile.ZipFile(tampon, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for goreli in sorted(dosyalar):
            bilgi = zipfile.ZipInfo(f"{ad}/{goreli}", date_time=(1980, 1, 1, 0, 0, 0))
            bilgi.external_attr = 0o100644 << 16
            bilgi.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(bilgi, dosyalar[goreli])
    return kunye, hashlib.sha256(kunye_bayt).hexdigest(), tampon.getvalue()


def main(argv):
    katalog = Path(argv[0])
    katalog.mkdir(parents=True, exist_ok=True)
    dizin, atlanan = {}, []
    for arsiv in sorted(katalog.glob("*.zip")):
        veri = arsiv.read_bytes()
        with zipfile.ZipFile(io.BytesIO(veri)) as z:
            kunye_adi = next(n for n in z.namelist() if n.count("/") == 1 and n.endswith("/manifest.json"))
            kunye_bayt = z.read(kunye_adi)
        kunye = json.loads(kunye_bayt)
        dizin[hashlib.sha256(kunye_bayt).hexdigest()] = {
            "ad": kunye["name"], "surum": kunye["version"], "arsiv_sha256": hashlib.sha256(veri).hexdigest(),
            "klasor": kunye["name"]}
    kalan, yenilenecek = list(argv[1:]), set()
    while "--dokumu-yenile" in kalan:
        i = kalan.index("--dokumu-yenile")
        yenilenecek.add(Path(kalan[i + 1]).resolve())
        del kalan[i]
    for yol in kalan:
        klasor = Path(yol)
        try:
            kunye, kunye_ozeti, veri = arsivle(klasor, klasor.resolve() in yenilenecek)
        except (OSError, KeyError, ValueError) as hata:
            atlanan.append(f"{klasor.name}: {type(hata).__name__}: {hata}")
            continue
        if kunye_ozeti in dizin:
            continue
        (katalog / f"{kunye['name']}-{kunye['version']}.zip").write_bytes(veri)
        dizin[kunye_ozeti] = {"ad": kunye["name"], "surum": kunye["version"],
                              "arsiv_sha256": hashlib.sha256(veri).hexdigest(), "klasor": klasor.name}
    (katalog / "dizin.json").write_text(json.dumps(dizin, ensure_ascii=False, sort_keys=True, indent=1) + "\n",
                                        encoding="utf-8")
    print(f"katalog: {len(dizin)} paket, atlanan {len(atlanan)}")
    for satir in atlanan:
        print("atlandı:", satir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
