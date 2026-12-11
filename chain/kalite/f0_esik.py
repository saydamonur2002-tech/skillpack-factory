"""F0 (PAT-150) modelsiz eşiklerin ölçümü.

Eşikleri değiştirmez; yalnız ölçer ve kanıt yazar. İki örneklem (PAT-138, PAT-150 11 Aralık kararı):

- sales beşlisi: csv-select-columns, sales-csv-read, sales-monthly-total, sales-xlsx-write (katalogdaki
  0.1.1) ve group-count 0.1.0 (10 aday arşivinden).
- xlsx beşlisi: xlsx-import-csv, xlsx-write-cell-range, xlsx-read-cell-range, xlsx-create-workbook,
  xlsx-create-pivot-table (excel-app-0.44.0.zip içinden).

Alt komutlar:

  beceri  Her becerinin paket içi vektörlerini (golden test) gerçek runner + kafesle koşar; her vektörü
          --tekrar kez (varsayılan 10) çalıştırır, beklenenle ve kendi arasında karşılaştırır; vaka
          türlerini (normal/sınır/hatalı) sayar; künyeden izlenebilirlik kartını çıkarır.
  sinir   Paket içinde sınır vakası olmayan üç beceri için kalite/f0_sinir.py'deki dış vakaları koşar.
  zincir  Bir demo senaryosunu --kez kez (varsayılan 20) ayrı süreçte koşar; her koşunun kabul sonucunu,
          XLSX özetini, işlemci süresini (wait4) ve en yüksek bellek kullanımını kaydeder.

Kullanım (chain/ içinden, kökle):
  $PY kalite/f0_esik.py beceri --python $PY --cikti runs/<ad>/beceri.json
  $PY kalite/f0_esik.py zincir --python $PY --senaryo aylik-satis --cikti runs/<ad>/zincir.json
"""
import argparse
import base64
import collections
import hashlib
import io
import json
import os
try:
    import resource
except ImportError:  # Windows: zincir ölçümü koşu kaydındaki kaynak özetini kullanır
    resource = None
import subprocess
import sys
import tempfile
import time
import zipfile
from pathlib import Path

CHAIN = Path(__file__).resolve().parent.parent
REPO = CHAIN.parent
sys.path.insert(0, str(CHAIN))

from skillchain.runner import Catalog, Environment, Runner, RunnerError, canonical  # noqa: E402

REGISTRY = REPO / "skillpack-registry-english-publication (1).zip"
REGISTRY_INNER = "examples/skillpack-10-candidate-packages-v0.1.0.zip"
EXCEL_APP = REPO / "excel-app-0.44.0.zip"

ORNEKLEM = {
    "sales": [
        ("csv-select-columns", "0.1.1", ("katalog", "csv-select-columns-0.1.1.zip")),
        ("sales-csv-read", "0.1.1", ("katalog", "sales-csv-read-0.1.1.zip")),
        ("sales-monthly-total", "0.1.1", ("katalog", "sales-monthly-total-0.1.1.zip")),
        ("sales-xlsx-write", "0.1.1", ("katalog", "sales-xlsx-write-0.1.1.zip")),
        ("group-count", "0.1.0", ("aday", "group-count-0.1.0.zip")),
    ],
    "xlsx": [
        ("xlsx-import-csv", "0.1.0", ("excel", "excel-app/skills/xlsx-import-csv-0.1.0.zip")),
        ("xlsx-write-cell-range", "0.1.0", ("excel", "excel-app/skills/xlsx-write-cell-range-0.1.0.zip")),
        ("xlsx-read-cell-range", "0.1.1", ("excel", "excel-app/skills/xlsx-read-cell-range-0.1.1.zip")),
        ("xlsx-create-workbook", "0.1.0", ("excel", "excel-app/skills/xlsx-create-workbook-0.1.0.zip")),
        ("xlsx-create-pivot-table", "0.1.0", ("excel", "excel-app/skills/xlsx-create-pivot-table-0.1.0.zip")),
    ],
}

# Vaka türü -> eşikteki sınıf (PAT-150, 14 Kasım: normal, sınır, hatalı girdi)
SINIF = {"typical": "normal", "boundary": "sinir", "edge": "sinir", "invalid": "hatali"}


def sha256(b):
    return hashlib.sha256(b).hexdigest()


def arsiv_bayti(kaynak):
    tur, yol = kaynak
    if tur == "katalog":
        return (CHAIN / "catalog" / yol).read_bytes()
    if tur == "aday":
        with zipfile.ZipFile(REGISTRY) as dis:
            with zipfile.ZipFile(io.BytesIO(dis.read(REGISTRY_INNER))) as ic:
                return ic.read(yol)
    with zipfile.ZipFile(EXCEL_APP) as z:
        return z.read(yol)


def xlsx_hucreleri(veri):
    """XLSX içeriği: sayfa ve hücre XML'i (docProps gibi zaman damgalı parçalar hariç)."""
    out = {}
    with zipfile.ZipFile(io.BytesIO(veri)) as z:
        for ad in sorted(z.namelist()):
            if ad.startswith("xl/worksheets/") or ad in ("xl/sharedStrings.xml", "xl/workbook.xml"):
                out[ad] = sha256(z.read(ad))
    return out


def anlamsal(deger):
    """Yanıtı karşılaştırma için normalize eder: base64 XLSX alanları hücre içeriğine indirgenir."""
    if isinstance(deger, dict):
        return {k: anlamsal(v) for k, v in sorted(deger.items())}
    if isinstance(deger, list):
        return [anlamsal(v) for v in deger]
    if isinstance(deger, str) and len(deger) > 64:
        try:
            ham = base64.b64decode(deger, validate=True)
            if ham[:2] == b"PK":
                return {"xlsx_icerik": xlsx_hucreleri(ham)}
        except (ValueError, zipfile.BadZipFile):
            pass
    return deger


def kart(manifest, dosyalar):
    """İzlenebilirlik kartı (PAT-150: repo, commit, lisans, sürüm, test raporu)."""
    kaynak = manifest.get("source")
    impl = manifest.get("implementation", {}).get("kind")
    return {
        "surum": manifest.get("version"),
        "lisans_birinci_taraf": manifest.get("license", {}).get("first_party"),
        "lisans_dosyasi": "LICENSE" in dosyalar,
        "uygulama_turu": impl,
        "kaynak_repo": (kaynak or {}).get("repository"),
        "kaynak_commit": (kaynak or {}).get("commit"),
        "test_dosyalari": all(f in dosyalar for f in ("tests/vectors.json", "tests/test_contract.py")),
        "usta_onayi_kunyede": manifest.get("usta_onayi"),
    }


def beceri(args):
    tekrar = args.tekrar
    sonuc = {"olcum": "f0-beceri/0.1", "tekrar": tekrar, "python": args.python, "orneklemler": {}}
    ru0 = resource.getrusage(resource.RUSAGE_CHILDREN)
    with tempfile.TemporaryDirectory(prefix="f0-katalog-") as kat:
        os.chmod(kat, 0o755)
        kayit = {}
        for orn, liste in ORNEKLEM.items():
            for ad, surum, kaynak in liste:
                veri = arsiv_bayti(kaynak)
                (Path(kat) / f"{ad}-{surum}.zip").write_bytes(veri)
                kayit[ad] = (orn, surum, sha256(veri), veri)
        runner = Runner(Catalog(kat), Environment(args.python))
        try:
            for orn, liste in ORNEKLEM.items():
                satirlar = []
                for ad, surum, _ in liste:
                    satirlar.append(tek_beceri(runner, ad, surum, kayit[ad], tekrar))
                sonuc["orneklemler"][orn] = satirlar
        finally:
            runner.close()
    ru1 = resource.getrusage(resource.RUSAGE_CHILDREN)
    sonuc["isci_cpu_s_toplam"] = round((ru1.ru_utime + ru1.ru_stime) - (ru0.ru_utime + ru0.ru_stime), 3)
    sonuc["isci_en_yuksek_rss_kb"] = ru1.ru_maxrss
    yaz(args.cikti, sonuc)
    ozet_yaz(sonuc)
    return 0


def tek_beceri(runner, ad, surum, kayit, tekrar):
    _, _, arsiv_sha, veri = kayit
    with zipfile.ZipFile(io.BytesIO(veri)) as z:
        dosyalar = {n[len(ad) + 1:]: z.read(n) for n in z.namelist() if not n.endswith("/")}
    manifest = json.loads(dosyalar["manifest.json"])
    vektorler = json.loads(dosyalar["tests/vectors.json"])
    satir = {"ad": ad, "surum": surum, "arsiv_sha256": arsiv_sha, "kart": kart(manifest, dosyalar),
             "vektor": len(vektorler),
             "siniflar": dict(collections.Counter(SINIF.get(v.get("case"), v.get("case")) for v in vektorler)),
             "kahin": dict(collections.Counter((v.get("oracle") or {}).get("kind") for v in vektorler))}
    try:
        runner.prepare(ad, surum, arsiv_sha)
    except RunnerError as exc:
        satir.update(calisir=False, hazirlik_hatasi=exc.code)
        return satir
    satir["calisir"] = True
    gecen, tekrar_ayni, ayrinti = 0, 0, []
    cpu0 = resource.getrusage(resource.RUSAGE_CHILDREN)
    for v in vektorler:
        ham = canonical(v["input"])[:-1]
        beklenen = canonical(v["expected"])
        govdeler, kodlar, sureler = [], [], []
        for _ in range(tekrar):
            t = time.monotonic()
            kod, govde = runner.call(ad, surum, arsiv_sha, ham)
            sureler.append(round((time.monotonic() - t) * 1000))
            govdeler.append(govde)
            kodlar.append(kod)
        dogru = [k == v["expected_exit"] and g == beklenen for k, g in zip(kodlar, govdeler)]
        bayt_ayni = len(set(govdeler)) == 1 and len(set(kodlar)) == 1
        anlam_ayni = bayt_ayni or len({json.dumps(anlamsal(json.loads(g)), sort_keys=True)
                                        for g in govdeler}) == 1
        gecen += all(dogru)
        tekrar_ayni += anlam_ayni
        ayrinti.append({"id": v["id"], "sinif": SINIF.get(v.get("case"), v.get("case")),
                        "beklenen_cikis": v["expected_exit"], "cikis": sorted(set(kodlar)),
                        "dogru": f"{sum(dogru)}/{tekrar}", "bayt_ayni": bayt_ayni,
                        "anlamsal_ayni": anlam_ayni, "yanit_sha256": sorted({sha256(g) for g in govdeler}),
                        "sure_ms_en_cok": max(sureler)})
    cpu1 = resource.getrusage(resource.RUSAGE_CHILDREN)
    satir.update(golden_gecen=gecen, tekrar_ayni=tekrar_ayni, vektorler=ayrinti,
                 isci_cpu_s=round((cpu1.ru_utime + cpu1.ru_stime) - (cpu0.ru_utime + cpu0.ru_stime), 3))
    return satir


def zincir(args):
    sonuc = {"olcum": "f0-zincir/0.1", "senaryo": args.senaryo, "kez": args.kez, "kosular": []}
    kok = Path(args.cikti).resolve().parent / f"zincir-{args.senaryo}"
    kok.mkdir(parents=True, exist_ok=False)
    for i in range(1, args.kez + 1):
        hedef = kok / f"{i:02d}"
        komut = [args.python, "demo/demo.py", "calistir", args.senaryo, "--python", args.python,
                 "--cikti", str(hedef)]
        t = time.monotonic()
        p = subprocess.Popen(komut, cwd=CHAIN, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        cikti = p.stdout.read().decode("utf-8", "replace")
        if hasattr(os, "wait4"):
            _, durum, ru = os.wait4(p.pid, 0)
            p.returncode = os.waitstatus_to_exitcode(durum)
            cpu_s = round(ru.ru_utime + ru.ru_stime, 3)
            rss_kb = ru.ru_maxrss // 1024 if sys.platform == "darwin" else ru.ru_maxrss
        else:
            p.wait()
            cpu_s = rss_kb = None
        sure = round((time.monotonic() - t) * 1000)
        ozet = json.loads((hedef / "ozet.json").read_text(encoding="utf-8")) if (hedef / "ozet.json").exists() else None
        xlsx = sorted(hedef.rglob("*.xlsx"))
        boyut = sum(f.stat().st_size for f in hedef.rglob("*") if f.is_file())
        loglar = sorted(hedef.rglob("run-log.json"))
        servis = any("service" in json.loads(f.read_text(encoding="utf-8")).get("events", []) or
                     any(e.get("type") == "service" for e in json.loads(f.read_text(encoding="utf-8")).get("events", [])
                         if isinstance(e, dict)) for f in loglar)
        if cpu_s is None:  # Windows: yürütücü + işçiler, koşu kaydının kaynak özetinden
            kaynak = [json.loads(f.read_text(encoding="utf-8")).get("resources") or {} for f in loglar]
            cpu_s = round(sum(r.get("workers_cpu_ms", 0) + r.get("executor_cpu_ms", 0) for r in kaynak) / 1000, 3)
            rss_kb = max([max(r.get("workers_max_rss_kb", 0), r.get("executor_max_rss_kb", 0)) for r in kaynak] or [0])
        sonuc["kosular"].append({
            "no": i, "cikis": p.returncode, "eslesti": "ESLESTI" in cikti and p.returncode == 0,
            "sure_ms": sure, "cpu_s": cpu_s, "en_yuksek_rss_kb": rss_kb,
            "cikti_bayt": boyut, "xlsx_sha256": [sha256(f.read_bytes()) for f in xlsx],
            "servis_cagrisi": servis, "ozet": ozet})
    k = sonuc["kosular"]
    sonuc["eslesen"] = sum(x["eslesti"] for x in k)
    sonuc["farkli_xlsx"] = sorted({s for x in k for s in x["xlsx_sha256"]})
    sonuc["ucretli_api_cagrisi"] = 0 if not any(x["servis_cagrisi"] for x in k) else None
    yaz(args.cikti, sonuc)
    print(f"{args.senaryo}: {sonuc['eslesen']}/{args.kez} eşleşti; farklı XLSX özeti {len(sonuc['farkli_xlsx'])}; "
          f"cpu en çok {max(x['cpu_s'] for x in k)} s; rss en çok {max(x['en_yuksek_rss_kb'] for x in k)} KB")
    return 0 if sonuc["eslesen"] == args.kez else 1


def sinir(args):
    """Paket dışı sınır vakaları (kalite/f0_sinir.py): beklenen hücre içeriği sözleşmeden elle türetildi."""
    sys.path.insert(0, str(CHAIN / "kalite"))
    from f0_sinir import vakalar  # noqa: E402
    from skillchain.xlsx_check import read_sheets  # noqa: E402
    liste = vakalar()
    gerekli = {(v["beceri"], v["surum"]) for v in liste}
    sonuc = {"olcum": "f0-sinir/0.1", "tekrar": args.tekrar, "python": args.python, "vakalar": []}
    with tempfile.TemporaryDirectory(prefix="f0-sinir-") as kat:
        os.chmod(kat, 0o755)
        kayit = {}
        for _, liste_ in ORNEKLEM.items():
            for ad, surum, kaynak in liste_:
                if (ad, surum) in gerekli:
                    veri = arsiv_bayti(kaynak)
                    (Path(kat) / f"{ad}-{surum}.zip").write_bytes(veri)
                    kayit[ad] = sha256(veri)
        runner = Runner(Catalog(kat), Environment(args.python))
        try:
            for ad, surum in sorted(gerekli):
                runner.prepare(ad, surum, kayit[ad])
            for v in liste:
                ham = canonical(v["girdi"])[:-1]
                govdeler, kodlar, kontrol = [], [], []
                for _ in range(args.tekrar):
                    kod, govde = runner.call(v["beceri"], v["surum"], kayit[v["beceri"]], ham)
                    govdeler.append(govde)
                    kodlar.append(kod)
                    kontrol.append(sinir_kontrol(v, kod, govde, read_sheets))
                hatalar = sorted({h for k in kontrol for h in k})
                sonuc["vakalar"].append({
                    "beceri": v["beceri"], "id": v["id"], "dayanak": v["dayanak"],
                    "beklenen_cikis": v["beklenen_cikis"], "cikis": sorted(set(kodlar)),
                    "dogru": f"{sum(not k for k in kontrol)}/{args.tekrar}",
                    "bayt_ayni": len(set(govdeler)) == 1 and len(set(kodlar)) == 1,
                    "yanit_sha256": sorted({sha256(g) for g in govdeler}), "uyusmazlik": hatalar})
        finally:
            runner.close()
    vk = sonuc["vakalar"]
    sonuc["gecen"] = sum(x["dogru"] == f"{args.tekrar}/{args.tekrar}" for x in vk)
    sonuc["toplam"] = len(vk)
    yaz(args.cikti, sonuc)
    for x in vk:
        print(f"  {x['beceri']:22} {x['id']:28} {x['dogru']:>6} bayt-aynı {x['bayt_ayni']} {x['uyusmazlik'] or ''}")
    print(f"sınır: {sonuc['gecen']}/{sonuc['toplam']} vaka {args.tekrar}/{args.tekrar} doğru")
    return 0 if sonuc["gecen"] == sonuc["toplam"] else 1


def sinir_kontrol(v, kod, govde, read_sheets):
    """Uyuşmazlıkların listesi; boş liste vakanın geçtiğini gösterir."""
    hatalar = []
    if kod != v["beklenen_cikis"]:
        hatalar.append(f"cikis {kod}")
    try:
        yanit = json.loads(govde)
    except ValueError:
        return hatalar + ["yanit JSON degil"]
    if "beklenen_hata" in v:
        if yanit.get("ok") is not False or (yanit.get("error") or {}).get("code") != v["beklenen_hata"]:
            hatalar.append(f"hata kodu {(yanit.get('error') or {}).get('code')}")
        return hatalar
    if yanit.get("ok") is not True:
        return hatalar + [f"ok degil: {(yanit.get('error') or {}).get('code')}"]
    with tempfile.NamedTemporaryFile(suffix=".xlsx") as f:
        f.write(base64.b64decode(yanit["result"]["xlsx_base64"]))
        f.flush()
        sayfalar = read_sheets(f.name)
    beklenen = v["beklenen_sayfalar"]
    if sorted(sayfalar) != sorted(beklenen):
        return hatalar + [f"sayfalar {sorted(sayfalar)}"]
    for ad, satirlar in beklenen.items():
        gercek = sayfalar[ad]
        if any(t != "text" for r in gercek for t, _ in r):
            hatalar.append(f"{ad}: metin olmayan hucre")
        if [[d for _, d in r] for r in gercek] != satirlar:
            hatalar.append(f"{ad}: hucre icerigi farkli")
    return hatalar


def yaz(yol, veri):
    yol = Path(yol)
    yol.parent.mkdir(parents=True, exist_ok=True)
    yol.write_text(json.dumps(veri, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")


def ozet_yaz(sonuc):
    for orn, satirlar in sonuc["orneklemler"].items():
        print(f"== {orn}")
        for s in satirlar:
            if not s["calisir"]:
                print(f"  {s['ad']:26} ÇALIŞMADI ({s['hazirlik_hatasi']}) vektör {s['vektor']} {s['siniflar']}")
                continue
            print(f"  {s['ad']:26} golden {s['golden_gecen']}/{s['vektor']}  tekrar-aynı "
                  f"{s['tekrar_ayni']}/{s['vektor']} (x{sonuc['tekrar']})  sınıflar {s['siniflar']}")


ONAY_DIZINI = CHAIN / "onay" / "usta"
ONAY_ALANLARI = {"role", "authority_id", "archive_sha256", "standard_version", "region", "status", "issued_at",
                 "expires_at", "evidence_id"}


def onay_denetle(ad, surum, arsiv, dizin=ONAY_DIZINI, simdi=None):
    """Bir paket arşivi için §9.2 usta kaydı: aynı özet, approved, süresi dolmamış, alanlar tam. (geçti, ayrıntı)"""
    simdi = simdi or time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    yol = Path(dizin) / f"{ad}-{surum}.usta.json"
    if not yol.is_file():
        return False, "kayıt yok"
    k = json.loads(yol.read_text(encoding="utf-8"))
    if set(k) != ONAY_ALANLARI:
        return False, "alanlar eksik ya da fazla"
    if k["role"] != "usta" or k["region"] is not None:
        return False, "rol usta değil"
    if k["archive_sha256"] != sha256(arsiv):
        return False, "arşiv özeti kayıttakiyle eşleşmiyor"
    if k["status"] != "approved":
        return False, f"durum {k['status']}"
    if k["expires_at"] is not None and k["expires_at"] <= simdi:
        return False, "süresi dolmuş"
    if not k["authority_id"] or not k["evidence_id"]:
        return False, "yetkili ya da kanıt boş"
    return True, f"{k['authority_id']}, {k['issued_at']}"


def onay(a):
    sonuc = {"olcum": "f0-onay/0.1", "paketler": []}
    for grup, liste in ORNEKLEM.items():
        for ad, surum, kaynak in liste:
            arsiv = arsiv_bayti(kaynak)
            with zipfile.ZipFile(io.BytesIO(arsiv)) as z:
                kunye = json.loads(z.read(f"{ad}/manifest.json"))
            gecti, ayrinti = onay_denetle(ad, surum, arsiv)
            sonuc["paketler"].append({"grup": grup, "ad": ad, "surum": surum, "arsiv_sha256": sha256(arsiv),
                                      "kunyede": kunye.get("usta_onayi"), "dis_kayit": gecti, "ayrinti": ayrinti})
            print(("ONAYLI  " if gecti else "ONAYSIZ ") + f"{grup} {ad} {surum}: {ayrinti}")
    gecen = sum(p["dis_kayit"] for p in sonuc["paketler"])
    sonuc["onayli"] = gecen
    print(f"{gecen}/{len(sonuc['paketler'])} paketin usta kaydı geçerli")
    Path(a.cikti).parent.mkdir(parents=True, exist_ok=True)
    Path(a.cikti).write_text(json.dumps(sonuc, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    return 0 if gecen == len(sonuc["paketler"]) else 1


def _utf8_cikis():
    """Windows'ta borulu çıktı cp1252 olabiliyor; Türkçe metin için UTF-8'e geç."""
    for akis in (sys.stdout, sys.stderr):
        if (getattr(akis, "encoding", "") or "").lower().replace("-", "") != "utf8":
            try:
                akis.reconfigure(encoding="utf-8")
            except (AttributeError, ValueError):
                pass


def main(argv=None):
    _utf8_cikis()
    p = argparse.ArgumentParser()
    alt = p.add_subparsers(dest="komut", required=True)
    b = alt.add_parser("beceri")
    b.add_argument("--python", required=True)
    b.add_argument("--tekrar", type=int, default=10)
    b.add_argument("--cikti", required=True)
    z = alt.add_parser("zincir")
    z.add_argument("--python", required=True)
    z.add_argument("--senaryo", default="aylik-satis")
    z.add_argument("--kez", type=int, default=20)
    z.add_argument("--cikti", required=True)
    s = alt.add_parser("sinir")
    s.add_argument("--python", required=True)
    s.add_argument("--tekrar", type=int, default=10)
    s.add_argument("--cikti", required=True)
    o = alt.add_parser("onay")
    o.add_argument("--cikti", required=True)
    a = p.parse_args(argv)
    return {"beceri": beceri, "zincir": zincir, "sinir": sinir, "onay": onay}[a.komut](a)


if __name__ == "__main__":
    raise SystemExit(main())
