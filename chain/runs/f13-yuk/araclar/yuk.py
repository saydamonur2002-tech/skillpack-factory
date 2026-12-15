"""F13 (PAT-63): sunucuya sürekli yük. Kullanım: python3 yuk.py <anahtar dosyası> <sunucu pid> <veri dizini> <csv> <süre s> <çıktı json>
Her an en çok 4 koşu açık tutar (kişi başı sınır). Her dakika sunucu belleğini ve veri dizini boyutunu yazar.
Anahtar dosyadan okunur, hiçbir kayda yazılmaz."""
import json, sys, time, urllib.request, urllib.error, hashlib, base64, os
from pathlib import Path
anahtar = Path(sys.argv[1]).read_text().strip(); pid = int(sys.argv[2]); veri = Path(sys.argv[3])
csv = Path(sys.argv[4]).read_text(encoding="utf-8"); sure = float(sys.argv[5]); cikti = Path(sys.argv[6])
URL = "http://127.0.0.1:8765/v1"
def istek(yol, govde=None):
    req = urllib.request.Request(URL + yol, data=None if govde is None else json.dumps(govde).encode(),
                                 headers={"Authorization": "Bearer " + anahtar, "Content-Type": "application/json"},
                                 method="GET" if govde is None else "POST")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, json.loads(r.read())
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read() or b"{}")
def rss_kb():
    for s in Path(f"/proc/{pid}/status").read_text().splitlines():
        if s.startswith("VmRSS:"):
            return int(s.split()[1])
def disk():
    n = b = 0
    for f in veri.rglob("*"):
        if f.is_file():
            n += 1; b += f.stat().st_size
    return n, b
t0 = time.monotonic(); acik = {}; biten = []; red = {}; ornek = []; sonraki_ornek = 0.0
while time.monotonic() - t0 < sure or acik:
    simdi = time.monotonic() - t0
    if simdi >= sonraki_ornek:
        n, b = disk()
        ornek.append({"s": round(simdi), "sunucu_rss_kb": rss_kb(), "veri_dosya": n, "veri_bayt": b,
                      "biten": len(biten), "acik": len(acik)})
        sonraki_ornek += 60
    while simdi < sure and len(acik) < 4:
        kod, g = istek("/kosular", {"is": "satis-aylik-xlsx", "girdiler": {"csv_text": csv}})
        if kod != 202:
            red[str(kod)] = red.get(str(kod), 0) + 1
            break
        acik[g["kosu_id"]] = time.monotonic()
    for kid in list(acik):
        kod, g = istek("/kosular/" + kid)
        if g.get("durum") in ("tamamlandi", "basarisiz", "iptal"):
            kayit = {"durum": g["durum"], "sure_ms": round((time.monotonic() - acik.pop(kid)) * 1000)}
            if g["durum"] == "tamamlandi":
                k2, s = istek(f"/kosular/{kid}/sonuc")
                kayit["sha256"] = {ad: hashlib.sha256(base64.b64decode(x["icerik_base64"])).hexdigest()
                                   for ad, x in sorted(s["ciktilar"].items())}
            biten.append(kayit)
    time.sleep(0.05)
n, b = disk()
ornek.append({"s": round(time.monotonic() - t0), "sunucu_rss_kb": rss_kb(), "veri_dosya": n, "veri_bayt": b,
              "biten": len(biten), "acik": 0})
durumlar = {}
for k in biten:
    durumlar[k["durum"]] = durumlar.get(k["durum"], 0) + 1
sureler = sorted(k["sure_ms"] for k in biten)
ozet = {"format": "f13-sunucu-yuk/0.1", "sure_s": round(time.monotonic() - t0), "biten": len(biten), "durumlar": durumlar,
        "cikti_sha256": sorted({json.dumps(k["sha256"], sort_keys=True) for k in biten if k.get("sha256")}), "red": red,
        "istek_sure_ms": {"en_az": sureler[0], "orta": sureler[len(sureler)//2], "en_cok": sureler[-1]} if sureler else None,
        "dakikalik": ornek}
cikti.write_text(json.dumps(ozet, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(json.dumps({k: v for k, v in ozet.items() if k != "dakikalik"}, ensure_ascii=False))
