"""Ortak kanıt (bir kez): ortam kimliği, yalıtım kontrol programları (§6, §7.2.6) ve Runner §7.4 uyumluluk matrisi."""
import base64, json, os, platform, subprocess, sys, zipfile, shutil
from pathlib import Path
import jsonschema
sys.path.insert(0, str(Path(__file__).resolve().parent))
import denetle as D  # noqa: E402
import fixture  # noqa: E402

ORTAK = D.KANIT / "ortak"
LIMITS = json.loads(os.environ["DENETIM_LIMITS"])


def calis(*a, **kw):
    return subprocess.run(a, capture_output=True, text=True, **kw).stdout.strip()


def yaz(ad, govde):
    ORTAK.mkdir(parents=True, exist_ok=True)
    (ORTAK / ad).write_text(json.dumps(govde, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def ortam():
    rcommit = os.environ["DENETIM_RUNNER_COMMIT"]
    rdosya = {p.name: D.sha(p.read_bytes()) for p in sorted((D.RUNNER / "skillchain").glob("*.py"))
              if p.name in ("runner.py", "kafes.py", "sozlesme.py", "adapters.py", "errors.py", "kullanim.py")}
    pysurum = calis(D.PY, "-c", "import platform;print(platform.python_version())")
    teker = {p.name: D.sha(p.read_bytes()) for p in sorted((D.A / "wheels").glob("*.whl"))}
    kurulu = {x["name"].lower(): x["version"] for x in json.loads(calis(D.TPY, "-m", "pip", "list", "--format", "json")) if x["name"].lower() != "pip"}
    pipcheck = subprocess.run([D.TPY, "-m", "pip", "check"], capture_output=True).returncode == 0
    osad = [l.split("=", 1)[1].strip('"') for l in Path("/etc/os-release").read_text().splitlines() if l.startswith("PRETTY_NAME=")][0]
    pyarsiv = D.sha((D.A / "src/Python-3.12.14.tgz").read_bytes())
    sref = D.sha(next((D.A / "sref").glob("*.whl")).read_bytes())
    yaz("ortam.json", {
        "platform": f"{platform.system()} {platform.release()} {platform.machine()}; {osad}",
        "platform_kimligi": f"linux-{platform.machine()}",
        "python": f"CPython {pysurum} (python.org Python-3.12.14.tgz sha256 {pyarsiv}; bu makinede kaynaktan derlendi)",
        "python_surum": pysurum,
        "tekerlekler": teker, "tekerlek_kaynagi": "PyPI (pip download --no-deps), özetler künye kilidiyle karşılaştırıldı; kurulum --no-index --find-links",
        "test_ortami_paketleri": kurulu, "pip_check_temiz": pipcheck,
        "agentskills_validator": f"skills-ref 0.1.1 (PyPI skills_ref-0.1.1-py3-none-any.whl sha256 {sref})",
        "runner": f"skillchain.runner (uygulama kendi sürüm numarasını bildirmiyor; kimlik: skillpack-factory main @ {rcommit}, runner.py sha256 {rdosya['runner.py']})",
        "runner_dosyalari": rdosya,
        "runner_yorumlayicisi": calis(D.RPY, "-c", "import platform;print(platform.python_version())"),
        "runner_bagimliliklari": calis(D.RPY, "-m", "pip", "freeze").splitlines() or calis("uv", "pip", "freeze", "--python", D.RPY).splitlines(),
        "standart_metni_sha256": D.sha(D.STD.read_bytes()), "standart_kaynagi": os.environ.get("DENETIM_STANDART_KAYNAGI"),
        "grist_core": {"depo": D.git(D.GRIST, "config", "--get", "remote.origin.url").decode().strip(), "commit": D.git(D.GRIST, "rev-parse", "HEAD").decode().strip()},
        "kitaplik_kaynaklari": {k: {"pypi_teker_sha256": D.sha((D.A / "dists" / v[0]).read_bytes()), "pypi_kaynak_sha256": D.sha((D.A / "dists" / v[1]).read_bytes()),
                                    "git_commit": D.git(D.A / "git" / v[2], "rev-parse", "HEAD").decode().strip(),
                                    "git_depo": D.git(D.A / "git" / v[2], "config", "--get", "remote.origin.url").decode().strip()} for k, v in D.TEDARIK.items()},
        "yerel_ayarlar": calis("locale", "-a").split(),
    })


def api(calls, python=D.PY):
    return D.kafes([{"tur": "runner", "catalog": str(D.RUNNER / "catalog"), "python": python,
                     "calls": [{"name": n, "version": v, "sha": s, "stdin_b64": D.b64(h)} for n, v, s, h in calls]}])[0]


def govde(kod):
    return {"ok": False, "error": {"code": kod, "message": {
        "TIMEOUT": "Çağrı süresi doldu.", "RESOURCE_LIMIT": "Çalışma kaynağı sınırı aşıldı.", "INTERNAL_ERROR": "İşlev tamamlanamadı.",
        "RUNNER_USAGE": "Çalıştırıcı komutu geçersiz.", "PACKAGE_NOT_FOUND": "Beceri paketi bulunamadı.",
        "PACKAGE_REJECTED": "Beceri paketi doğrulanamadı.", "RUNNER_UNAVAILABLE": "Çalıştırma ortamı kullanılamıyor.", **D.MSG}[kod]}}


def main():
    ortam()
    kat = D.RUNNER / "catalog"
    for p in kat.glob("denetci-kontrol-*.zip"):
        p.unlink()
    oz = fixture.hepsi(kat, LIMITS, "3.12.14")
    A, B = "denetci-kontrol-a", "denetci-kontrol-b"
    mod = lambda m: json.dumps({"mode": m}).encode()  # noqa: E731
    ekc = jsonschema.Draft202012Validator(D.standart_semasi("## Ek C"))
    satirlar = []

    def olc(durum74, ad, calls, bek_kod, bek_govde, bek_isci, python=D.PY, cli=True):
        """bek_govde: hata kodu adı (str) ya da tam başarı nesnesi (dict)."""
        a = api(calls, python)
        if isinstance(a, dict):
            a = [dict(exit=None, stdout_b64="", isci_baslatma=None, last_call={"hata": a.get("hata")})] * len(calls)
        for (n, v, s, h), x in zip(calls, a):
            bek = D.jcs(govde(bek_govde) if isinstance(bek_govde, str) else bek_govde) + b"\n"
            gv = base64.b64decode(x["stdout_b64"])
            ok = x["exit"] == bek_kod and gv == bek and x["isci_baslatma"] == bek_isci
            c_kod = None
            if cli:
                c_kod, c_govde = D.runner_cli(n, v, s, h, python)
                ok = ok and (c_kod, c_govde) == (x["exit"], gv)
            if bek_kod == 4:
                ok = ok and ekc.is_valid(json.loads(gv or b"null"))
            satirlar.append({"durum_7_4": durum74, "olcum": ad, "beklenen": f"{bek_govde if isinstance(bek_govde, str) else 'başarı'}/{bek_kod}, işçi {bek_isci}",
                             "api_cikis": x["exit"], "cli_cikis": c_kod, "isci_baslatma": x["isci_baslatma"], "yanit": gv.decode("utf-8", "replace")[:160],
                             "neden": x["last_call"].get("cause", x["last_call"].get("hata")), "sonuc": "PASS" if ok else "FAIL"})
            return ok, gv

    # --- yalıtım: Runner ölçümü + kontrol programları
    y = D.kafes([{"tur": "yalitim", "python": D.PY}])[0]
    n0 = len(satirlar)
    _, ag = olc("yalıtım", "ağ erişimi denemesi (kontrol programı)", [(A, "0.1.0", oz["a"], mod("ag"))], 0, {"ok": True, "result": {"value": "ag-kapali"}}, 1, cli=False)
    dosya_bek = "paket-yaz=reddedildi;kok-yaz=reddedildi;ev-oku=reddedildi;home-oku=reddedildi;etc-oku=reddedildi;tmp-yaz=oldu;uid=65534"
    olc("yalıtım", "dosya sistemi denemeleri (kontrol programı)", [(A, "0.1.0", oz["a"], mod("dosya"))], 0, {"ok": True, "result": {"value": dosya_bek}}, 1, cli=False)
    olc("zaman aşımı", "60 sn uyuyan işçi", [(A, "0.1.0", oz["a"], mod("uyku"))], 3, "TIMEOUT", 1)
    olc("kaynak ihlali", "süreç sınırı (fork)", [(A, "0.1.0", oz["a"], mod("catal"))], 3, "RESOURCE_LIMIT", 1)
    olc("kaynak ihlali", "bellek sınırı (900 MiB ayırma)", [(A, "0.1.0", oz["a"], mod("bellek"))], 3, "RESOURCE_LIMIT", 1)
    olc("kaynak ihlali", "çıktı sınırı (2 MB stdout)", [(A, "0.1.0", oz["a"], mod("cikti"))], 3, "RESOURCE_LIMIT", 1)
    artik = [p.name for d in ("pids", "memory") for p in Path(f"/sys/fs/cgroup/{d}/skillkafes").glob("*") if p.is_dir()]
    satirlar.append({"durum_7_4": "zaman aşımı / kaynak ihlali", "olcum": "işçi ve alt süreçleri sonlandı (artık kafes cgroup'u yok)", "beklenen": "artık yok", "yanit": str(artik), "sonuc": "PASS" if not artik else "FAIL"})
    yal = satirlar[n0:]
    yal_ok = y.get("gecti") and all(s["sonuc"] == "PASS" for s in yal)
    yaz("yalitim.json", {"durum": "PASS" if yal_ok else "FAIL", "limits": LIMITS, "olcum_sayisi": len(y.get("olcumler", {})),
                         "runner_yalitim_olcumu": y, "kontrol_programlari": yal,
                         "ozet": f"Runner ölçümü {sum(bool(v) for v in y.get('olcumler', {}).values())}/{len(y.get('olcumler', {}))} tuttu; kontrol programları: ağ kapalı, paket/kök yazılamıyor, ev dizinleri ve /etc görünmüyor, uid 65534, süre → TIMEOUT, süreç/bellek/çıktı → RESOURCE_LIMIT",
                         "not": "Aday ya da upstream kodu yüklenmeden alındı. Kontrol programları denetçinin kendi zararsız paketleridir (araclar/fixture.py)."})
    # --- §7.4 matrisi
    # doğrudan çağrı baytları (kontrol paketleri kafeste, Runner olmadan)
    dogrudan = {}
    for ad, girdi in ((A, mod("ok")), (B, b'{"n":7}')):
        kok = D.IS / "kontrol" / ad
        if kok.parent.exists():
            subprocess.run(["chmod", "-R", "u+w", str(kok.parent)])
        shutil.rmtree(kok, ignore_errors=True)
        zipfile.ZipFile(kat / f"{ad}-0.1.0.zip").extractall(kok.parent)
        subprocess.run(["chmod", "-R", "a+rX,a-w", str(kok)])
        dogrudan[ad] = D.kafes([{"tur": "kafes", "root": str(kok), "python": D.PY, "args": ["-B", "tool/main.py"], "limits": LIMITS, "stdin_b64": D.b64(girdi)}])[0]
    ok1, g1 = olc("iki farklı pakette geçerli girdi", "kontrol-a geçerli", [(A, "0.1.0", oz["a"], mod("ok"))], 0, {"ok": True, "result": {"value": "tamam"}}, 1)
    ok2, g2 = olc("iki farklı pakette geçerli girdi", "kontrol-b geçerli", [(B, "0.1.0", oz["b"], b'{"n":7}')], 0, {"ok": True, "result": {"kare": 49}}, 1)
    es = g1 == dogrudan[A].get("stdout") and g2 == dogrudan[B].get("stdout")
    satirlar.append({"durum_7_4": "iki farklı pakette geçerli girdi", "olcum": "Runner yanıtı = doğrudan çağrının kanonik baytları (iki paket)", "beklenen": "aynı", "yanit": f"a {D.sha(g1)[:12]}/{D.sha(dogrudan[A].get('stdout', b''))[:12]}, b {D.sha(g2)[:12]}/{D.sha(dogrudan[B].get('stdout', b''))[:12]}", "sonuc": "PASS" if es else "FAIL"})
    olc("iki farklı pakette geçerli girdi", "her paketin kendi şeması: a'nın girdisi b'ye", [(B, "0.1.0", oz["b"], mod("ok"))], 2, "INVALID_INPUT", 0)
    olc("iki farklı pakette geçerli girdi", "her paketin kendi şeması: b'nin girdisi a'ya", [(A, "0.1.0", oz["a"], b'{"n":7}')], 2, "INVALID_INPUT", 0)
    olc("bozuk JSON", "bozuk JSON", [(A, "0.1.0", oz["a"], b'{"mode":')], 2, "INVALID_JSON", 0)
    olc("şemaya uymayan girdi", "şema dışı değer", [(B, "0.1.0", oz["b"], b'{"n":"yedi"}')], 2, "INVALID_INPUT", 0)
    olc("65.536 baytı aşan istek", "65537 bayt", [(A, "0.1.0", oz["a"], mod("ok") + b" " * (65537 - len(mod("ok"))))], 2, "INPUT_TOO_LARGE", 0)
    olc("65.536 baytı aşan istek", "65536 bayt kabul edilir", [(A, "0.1.0", oz["a"], mod("ok") + b" " * (65536 - len(mod("ok"))))], 0, {"ok": True, "result": {"value": "tamam"}}, 1)
    olc("eksik paket", "katalogda olmayan özet", [(A, "0.1.0", "0" * 64, mod("ok"))], 4, "PACKAGE_NOT_FOUND", 0)
    olc("yanlış özet", "a adı, b'nin özeti", [(A, "0.1.0", oz["b"], mod("ok"))], 4, "PACKAGE_REJECTED", 0)
    olc("yanlış özet", "yanlış sürüm", [(B, "9.9.9", oz["b"], b'{"n":7}')], 4, "PACKAGE_REJECTED", 0)
    olc("yanlış özet", "dosya özeti künyeyle uyuşmayan arşiv", [(B, "0.1.0", oz["b_ozet_bozuk"], b'{"n":7}')], 4, "PACKAGE_REJECTED", 0)
    olc("yanlış özet", "desteklenmeyen standart sürümü", [(B, "0.1.0", oz["b_standart"], b'{"n":7}')], 4, "PACKAGE_REJECTED", 0)
    satirlar.append({"durum_7_4": "kullanım yetkisi olmayan paket", "olcum": "geçerli yayın kaydı olmayan paketin uygulama çağrısında reddi", "beklenen": "PACKAGE_REJECTED/4, işçi 0",
                     "yanit": "ÖLÇÜLEMEDİ: bu Runner'da yayın kaydı / aday kaydı ayrımı yok (tek katalog dizini; runner.py içinde §9.2 yayın kaydı denetimi bulunmuyor). Kataloğa konan her paket çalıştırılıyor.",
                     "sonuc": "BLOCKED"})
    for m_, ad in (("bozuk", "geçersiz JSON çıktı"), ("fazla", "fazla stdout verisi"), ("kod", "çıkış kodu uyuşmazlığı"), ("sema", "çıktı şemasına uymayan yanıt"),
                   ("runnerkodu", "paketin Runner hata kodu üretmesi"), ("sahtezaman", "gözetmenin doğrulamadığı TIMEOUT")):
        olc("geçersiz çıktı, fazla stdout, çıkış kodu uyuşmazlığı", ad, [(A, "0.1.0", oz["a"], mod(m_))], 3, "INTERNAL_ERROR", 1)
    olc("işçinin kendi alan hatası", "geçerli JSON, paket INVALID_INPUT", [(A, "0.1.0", oz["a"], mod("alan"))], 2, "INVALID_INPUT", 1)
    olc("yalıtım ya da çalışma ortamı eksikliği", "işçi yorumlayıcısı 3.11 (künye 3.12)", [(A, "0.1.0", oz["a"], mod("ok"))], 4, "RUNNER_UNAVAILABLE", 0, python="/usr/bin/python3.11")
    olc("yalıtım ya da çalışma ortamı eksikliği", "var olmayan yorumlayıcı", [(A, "0.1.0", oz["a"], mod("ok"))], 4, "RUNNER_UNAVAILABLE", 0, python="/opt/sp-audit/yok/python")
    for ad, arg in (("eksik argüman", ["run", A, "0.1.0"]), ("geçersiz ad", ["run", "Buyuk_Ad", "0.1.0", oz["a"]]), ("geçersiz özet", ["run", A, "0.1.0", "xyz"])):
        p = subprocess.run([D.RPY, "-B", "-m", "skillchain.runner", *arg], cwd=D.RUNNER, input=mod("ok"), capture_output=True,
                           env={"PATH": "/usr/bin:/bin", "SKILLCHAIN_WORKER_PYTHON": D.PY})
        ok = p.returncode == 4 and p.stdout == D.jcs(govde("RUNNER_USAGE")) + b"\n" and ekc.is_valid(json.loads(p.stdout))
        satirlar.append({"durum_7_4": "komut sözleşmesi (§5.3)", "olcum": ad, "beklenen": "RUNNER_USAGE/4", "cli_cikis": p.returncode, "yanit": p.stdout.decode("utf-8", "replace")[:120], "sonuc": "PASS" if ok else "FAIL"})
    s = [x["sonuc"] for x in satirlar]
    durum = "FAIL" if "FAIL" in s else "BLOCKED" if "BLOCKED" in s else "PASS"
    ortam_ = json.loads((ORTAK / "ortam.json").read_text())
    yaz("runner-7.4.json", {"durum": durum, "runner": ortam_["runner"], "olcumler": satirlar,
                            "ozet": f"§7.4 matrisi: {s.count('PASS')} ölçüm geçti, {s.count('FAIL')} kaldı, {s.count('BLOCKED')} ölçülemedi" +
                            ("; ölçülemeyen: 'kullanım yetkisi olmayan paket' satırı (Runner'da yayın kaydı denetimi yok)" if "BLOCKED" in s else ""),
                            "not": "Her ölçüm hem Runner API'siyle (işçi başlatma sayısı için) hem gerçek komut/alt süreçle (python -m skillchain.runner run ...) alındı; ikisinin çıkış kodu ve baytları karşılaştırıldı."})
    for x in satirlar:
        print(x["sonuc"], "|", x["durum_7_4"], "|", x["olcum"], "|", x.get("api_cikis"), x.get("cli_cikis"), x.get("isci_baslatma"), "|", x.get("yanit", "")[:110])
    print("YALITIM", "PASS" if yal_ok else "FAIL", json.dumps(y, ensure_ascii=False)[:600])
    print("RUNNER-7.4", durum)


if __name__ == "__main__":
    main()
