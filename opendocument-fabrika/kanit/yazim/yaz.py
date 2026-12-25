"""Yazım aracı (depoya girmez): bir iş tarifinden perform.py, kıyas betiği ve tanim.py yazar; kıyası çalıştırır."""
import ast, base64, json, re, subprocess, sys
from pathlib import Path
C = "5c9986b360e1e318fd8eff5d3538509dfad62a3b"
FAB = Path("/home/user/skillpack-factory/chain/fabrika")
KAYNAK = FAB / "kaynaklar" / f"open-document-skills-{C}"
UP = Path("/tmp/claude-0/s/829310560760/scratchpad/ods/src")
BETIKLER = KAYNAK / "skills/odt/scripts"
B64 = "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$"
ODT = {"type": "string", "pattern": B64}

def fixture(ad):
    return base64.b64encode((KAYNAK / "tests/fixtures" / ad).read_bytes()).decode("ascii")

def bagimliliklar(betik):
    gorulen, sira = set(), [betik, "odt_common"]
    while sira:
        m = sira.pop()
        if m in gorulen or not (BETIKLER / f"{m}.py").is_file():
            continue
        gorulen.add(m)
        sira += re.findall(r"^\s*(?:from|import)\s+(\w+)", (BETIKLER / f"{m}.py").read_text(encoding="utf-8"), re.M)
    return [f"skills/odt/scripts/{betik}.py"] + sorted(f"skills/odt/scripts/{m}.py" for m in gorulen if m != betik) + [
        "odf_lib/__init__.py", "odf_lib/citation_mapping.py", "odf_lib/odf_common.py", "odf_lib/themes.py"]

ORACLE = '''"""Gerçek betiğin doğrudan çağrısı ve sabit çıktı eşlemesi. Ortam: Python 3.12 standart kitaplığı. Kullanım:
    python upstream-oracle.py <open-document-skills commit %(C)s çıkarımının kökü>
Girdi eşlemesi: girdideki dosyalar geçici dizine yazılır; değiştirilmemiş skills/odt/scripts/%(betik)s.py main() işlevi
aşağıdaki `argumanlar` ile çağrılır.
Çıktı eşlemesi: %(cikti_aciklama)s"""
import base64, contextlib, importlib, io, json, re, sys, tempfile, zipfile
from pathlib import Path
sys.path.insert(0, str(Path(sys.argv[1]) / "skills/odt/scripts"))
sys.stdout.reconfigure(encoding="utf-8")
betik = importlib.import_module(%(betik)r)
ORNEKLER = %(ornekler)s


def dosyalar(girdi):
    return %(dosyalar)s


def argumanlar(dizin, girdi):
    return %(argumanlar)s


def saatsiz(veri, girdi_odt):
    """meta.xml içindeki oluşturma ve değiştirme zamanı girdi belgesindeki değerine döndürülür (girdide yoksa silinir);
    arşiv aynı üyelerle sabit 1980-01-01 tarihiyle yeniden yazılır."""
    kaynak, hedef = zipfile.ZipFile(io.BytesIO(veri)), io.BytesIO()
    eski = zipfile.ZipFile(io.BytesIO(girdi_odt)).read("meta.xml") if girdi_odt else b""
    with zipfile.ZipFile(hedef, "w") as arsiv:
        for uye in kaynak.infolist():
            icerik = kaynak.read(uye)
            if uye.filename == "meta.xml":
                for oge in (b"creation-date", b"modification-date"):
                    desen = b"<meta:" + oge + b">[^<]*</meta:" + oge + b">"
                    onceki = re.search(desen, eski)
                    icerik = re.sub(desen, onceki.group(0) if onceki else b"", icerik)
                if b"<meta:" not in icerik:
                    icerik = icerik.replace(b' xmlns:meta="urn:oasis:names:tc:opendocument:xmlns:meta:1.0"', b"")
            arsiv.writestr(zipfile.ZipInfo(uye.filename, (1980, 1, 1, 0, 0, 0)), icerik, compress_type=uye.compress_type)
    return hedef.getvalue()


for kimlik, girdi in ORNEKLER.items():
    with tempfile.TemporaryDirectory() as gecici:
        dizin = Path(gecici)
        for dosya, veri in dosyalar(girdi).items():
            (dizin / dosya).write_bytes(veri)
        yazilan = io.StringIO()
        sys.argv = [%(betik)r + ".py"] + argumanlar(dizin, girdi)
        try:
            with contextlib.redirect_stdout(yazilan), contextlib.redirect_stderr(io.StringIO()):
                betik.main()
        except SystemExit as cikis:
            if cikis.code not in (None, 0):
                print(kimlik, "ValueError")
                continue
        except Exception as hata:
            print(kimlik, type(hata).__name__)
            continue
        %(sonuc)s
'''
SONUC = {
    "odt": ('girdi_odt = base64.b64decode(girdi["odt_base64"]) if "odt_base64" in girdi else None\n'
            '        print(kimlik, repr({"odt_base64": base64.b64encode(saatsiz((dizin / "cikti.odt").read_bytes(), girdi_odt)).decode("ascii")}))',
            "üretilen ODT dosyasından yalnız saat çıkarılır (aşağıdaki `saatsiz`) ve baytları Base64 metni olur.",
            '{"odt_base64": odt_betigi(%(betik)r, %(dosyalar)s, lambda dizin: %(argumanlar)s, "cikti.odt")}'),
    "json": ("print(kimlik, repr(json.loads(yazilan.getvalue())))", "betiğin standart çıktısındaki JSON ayrıştırılır.",
             "json.loads(odt_betigi(%(betik)r, %(dosyalar)s, lambda dizin: %(argumanlar)s))"),
    "metin": ("print(kimlik, repr(yazilan.getvalue()))", "betiğin standart çıktısı metin olarak verilir.",
              "odt_betigi(%(betik)r, %(dosyalar)s, lambda dizin: %(argumanlar)s)"),
}

def yaz(i):
    ad, betik, tur = i["ad"], i["betik"], i["tur"]
    hedef = FAB / "beceriler" / ad; hedef.mkdir(parents=True, exist_ok=True)
    sonuc_kodu, cikti_aciklama, perform_ifade = SONUC[tur]
    ornek_girdileri = {o["id"]: o["input"] for o in i["ornekler"]}
    oracle = ORACLE % {"C": C, "betik": betik, "cikti_aciklama": cikti_aciklama, "ornekler": repr(ornek_girdileri),
                       "dosyalar": i["dosyalar"], "argumanlar": i["argumanlar"], "sonuc": sonuc_kodu}
    calisma = Path(f"oracle-{ad}.py"); calisma.write_text(oracle, encoding="utf-8")
    cikti = []
    for _ in range(2):
        r = subprocess.run(["/home/py312/bin/python", "-s", "-E", "-B", str(calisma), str(UP)], capture_output=True, text=True)
        assert r.returncode == 0, r.stderr[-1500:]
        cikti.append(r.stdout)
    assert cikti[0] == cikti[1], f"{ad}: kıyas iki koşuda farklı"
    Path(f"oracle-{ad}.txt").write_text(cikti[0], encoding="utf-8")
    beklenen = {}
    for satir in cikti[0].splitlines():
        k, _, v = satir.partition(" ")
        beklenen[k] = v
    vekt = []
    for o in i["ornekler"]:
        v = {"id": o["id"], "case": o["case"], "covers": o.get("covers", []), "oracle": f"upstream:{o['id']}", "input": o["input"]}
        if o["case"] == "invalid":
            assert beklenen[o["id"]] == "ValueError", (ad, o["id"], beklenen[o["id"]])
            v.pop("covers")
        else:
            assert beklenen[o["id"]] not in ("ValueError",) and not re.fullmatch(r"\w+", beklenen[o["id"]]), (ad, o["id"], beklenen[o["id"]])
            v["expected"] = ast.literal_eval(beklenen[o["id"]])
        vekt.append(v)
    ilk = i["ornekler"][0]["input"]
    gerekli = i["girdi"]["required"]
    vekt.append({"id": "gecersiz-fazla-alan", "case": "invalid", "oracle": "sozlesme", "input": {**ilk, "ek_alan": 1}})
    vekt.append({"id": "gecersiz-eksik-alan", "case": "invalid", "oracle": "sozlesme", "input": {k: v for k, v in ilk.items() if k != gerekli[0]}})
    vekt.append({"id": "gecersiz-tur", "case": "invalid", "oracle": "sozlesme", "input": {**ilk, gerekli[0]: 1}})
    kod = bagimliliklar(betik)
    donus = {"odt": ('kaynak, hedef = zipfile.ZipFile(dizin / "cikti.odt"), io.BytesIO()\n'
                     '        with zipfile.ZipFile(hedef, "w") as arsiv:  # arşiv girdilerinin tarihi sabit 1980-01-01 yazılır\n'
                     '            for uye in kaynak.infolist():\n'
                     '                arsiv.writestr(zipfile.ZipInfo(uye.filename, (1980, 1, 1, 0, 0, 0)), kaynak.read(uye),\n'
                     '                               compress_type=uye.compress_type)\n'
                     '        return {"odt_base64": base64.b64encode(hedef.getvalue()).decode("ascii")}'),
             "json": "return json.loads(yazilan.getvalue())", "metin": "return yazilan.getvalue()"}[tur]
    (hedef / "perform.py").write_text(
        f"# Bağlama: Open Document Skills (https://github.com/leiverkus/open-document-skills commit {C}) kaynağı ayrı kurulu\n"
        f"# bağımlılıktan (open-document-skills-odt 1.15.0) yüklenir ve skills/odt/scripts/{betik}.py betiğinin main() işlevi çağrılır.\n"
        "# Bu dosyada kaynak kodu yoktur; yalnız girdi-çıktı uyarlamasıdır.\n"
        "import base64\nimport contextlib\nimport io\nimport json\nimport sys\nimport tempfile\nimport zipfile\nfrom pathlib import Path\n\n"
        "import open_document_skills_odt\n\n\n"
        "def perform(girdi):\n"
        '    sys.path.insert(0, str(Path(list(open_document_skills_odt.__path__)[0]) / "skills" / "odt" / "scripts"))\n'
        f"    import {betik} as betik\n"
        "    with tempfile.TemporaryDirectory() as gecici:\n"
        "        dizin = Path(gecici)\n"
        f"        for dosya, veri in ({i['dosyalar']}).items():\n"
        "            (dizin / dosya).write_bytes(veri)\n"
        f"        yazilan, sys.argv = io.StringIO(), [{betik + '.py'!r}] + {i['argumanlar']}\n"
        "        try:\n"
        "            with contextlib.redirect_stdout(yazilan), contextlib.redirect_stderr(io.StringIO()):\n"
        "                betik.main()\n"
        "        except SystemExit as cikis:  # betiğin girdiyi reddi INVALID_INPUT olur\n"
        "            if cikis.code not in (None, 0):\n"
        "                raise ValueError(str(cikis.code)) from None\n"
        f"        {donus}\n", encoding="utf-8")
    sonuc_sema = {"odt": {"type": "object", "additionalProperties": False, "required": ["odt_base64"], "properties": {"odt_base64": ODT}},
                  "metin": {"type": "string"}}.get(tur) or i["sonuc"]
    testler = i["testler"]
    veriler = i.get("veriler", [])
    cagri = f"python {betik}.py " + i["cagri"]
    govde = f"""## Görev

{i['gorev']} Paket yalnız bu işi yapar.

Kaynak betiğin açıklaması: {i['kaynak_aciklama']}

## İşlev

{i['islev']} Kaynağın komut satırındaki karşılığı: `{cagri}`. Kaynak kod pakette değil, ayrı kurulan
`open-document-skills-odt 1.15.0` bağımlılığındadır.

## Sınırlar

- Girdi en çok 65.536 bayttır (Base64 ile yaklaşık 48 KB'lık belge). Şemada olmayan alan ve tür kabul edilmez.
{i.get('sinirlar', '')}{'''- Kaynaktan kasıtlı fark (standart §6 için): bağımlılıktaki kaynaktan saati yazan beş satır çıkarılmıştır; belgeye oluşturma ya da
  değiştirme zamanı yazılmaz. Arşiv girdilerinin tarihi sabit 1980-01-01 yazılır. Belgenin öteki baytları kaynağın ürettiğiyle aynıdır.
''' if tur == 'odt' else ''}- Betiğin reddettiği girdi (bulunamayan metin, geçersiz değer vb.) `INVALID_INPUT` verir."""
    t = {
        "COMMIT": C, "AD": ad, "SURUM": i.get("surum", "1.1.0"), "ACIKLAMA": i["aciklama"], "GOVDE": govde,
        "GIRDI_SEMASI": i["girdi"], "SONUC_SEMASI": sonuc_sema, "GOMULU": [],
        "EK_BAGIMLILIK": [{"ad": "open-document-skills-odt", "surum": "1.15.0", "dagitim": "open_document_skills_odt-1.15.0-py3-none-any.whl",
                           "sha256": "2d66837faf63aadbf93b5c4ba8c4a39b677fe9a8457b4a0b8282a5ca28db4084", "spdx": "MIT",
                           "hak_sahibi": "Patrick Leiverkus", "lisans_dosyasi": "open-document-skills-LICENSE"}],
        "BOLUMLER": i["bolumler"], "SINIRLAR": i.get("sinir_kimlikleri", []), "UCLAR": i.get("uclar", []), "KAPSAM": i["kapsam"],
        "BOS_GEREKCE": {k: v for k, v in (("boundaries", "kaynağın testleri bu iş için sınır değeri örneği vermez."),
                                            ("known_edge_cases", "kaynağın testlerindeki örnekler girdi sınıfı olarak kapsanır."))
                        if not i.get({"boundaries": "sinir_kimlikleri", "known_edge_cases": "uclar"}[k])},
        "VEKTORLER": vekt, "ORNEK_GECERLI": i["ornekler"][0]["id"], "ORNEK_GECERSIZ": "gecersiz-fazla-alan", "DOGRULUK": "sozlesme",
        "BEKLENEN_MD": ("# Beklenen sonuçlar\n\nGirdiler kaynağın kendi testlerindeki örneklerdir (" + ", ".join(f"`{x}`" for x in testler)
                        + f"; {i['ornek_yeri']}). Beklenen değerler commit {C} üzerindeki değiştirilmemiş `skills/odt/scripts/{betik}.py` "
                        "betiğinin ayrı süreçteki koşusundan, beceri koşusundan önce alınmıştır (references/upstream-oracle.py)"
                        + ("; üretilen belgeden yalnız saat çıkarılmıştır (oluşturma ve değiştirme zamanı, arşiv tarihleri)" if tur == "odt" else "")
                        + ". Kıyas betiği iki ayrı koşuda aynı çıktıyı verdi. `gecersiz-…` girdileri girdi şemasına dayanır.\n"),
        "KAYNAK": ("Çalışan kod pakette değildir: `open-document-skills-odt 1.15.0` bağımlılığı, aynı commit'teki `odf_lib` ve "
                   "`skills/odt/scripts` dosyalarıdır; yalnız saati yazan beş satır çıkarılmıştır (create_minimal_odt.py 194-195, "
                   "odf_lib/odf_common.py 315-317). references/upstream/ altındaki betik, commit'teki değişmemiş haliyle kanıttır."),
        "OGRETI": i["ogreti"],
        "UPSTREAM": {
            "yerel_kok": f"kaynaklar/open-document-skills-{C}", "repository": "https://github.com/leiverkus/open-document-skills",
            "commit": C, "entry_path": f"skills/odt/scripts/{betik}.py", "symbol": "main",
            "calisma_yolu": ("kaynak, saati yazan beş satırı çıkarılmış olarak, `open-document-skills-odt 1.15.0` dağıtımından "
                             "çalışma zamanı bağımlılığı olarak kurulur; pakete kopyalanmaz."),
            "kiyas_ortami": "Python 3.12 standart kitaplığıyla; argüman olarak commit çıkarımının kökü verilir",
            "kopya_yollari": [],
            "esleme": (f"perform, girdiyi geçici dosyalara yazar ve `{betik}.main()` işlevini `{i['cagri']}` argümanlarıyla çağırır; "
                       + {"odt": "üretilen ODT dosyasını Base64 olarak verir. ", "json": "standart çıktıdaki JSON'u ayrıştırıp verir. ",
                          "metin": "standart çıktıyı metin olarak verir. "}[tur]
                       + "Kaynağa göre değişiklikler: bağımlılıktaki kaynaktan belgeye saat yazan beş satır çıkarıldı; bağlama çıktı "
                         "arşivini sabit tarihle yeniden yazar. Betiğin `SystemExit` ile reddi `INVALID_INPUT` olur."),
            "files": [{"upstream_path": y, "role": "code"} for y in kod[:1]]
                     + [{"upstream_path": y, "role": "test"} for y in testler]
                     + [{"upstream_path": y, "role": "data"} for y in veriler]
                     + [{"upstream_path": "LICENSE", "role": "license", "package_path": "licenses/open-document-skills-LICENSE"}],
            "bilesen": "open-document-skills", "spdx": "MIT",
            "bildirim": ("Skillpack contributors · MIT\n"
                         "Bu pakette üçüncü taraf malzeme vardır: Open Document Skills (https://github.com/leiverkus/open-document-skills "
                         f"commit {C}, MIT).\nCopyright (c) 2026 Patrick Leiverkus\n"
                         "Kaynak pakete kopyalanmadı; çalışma zamanı bağımlılığı open-document-skills-odt 1.15.0 olarak kurulur. Bu dağıtımda "
                         "saati yazan beş satır çıkarılmıştır (değişiklik kaydı SOURCE.md). Lisans metni "
                         "licenses/open-document-skills-LICENSE içindedir.\n"
                         "Ortam bileşenleri (jsonschema, rfc8785 ve bağımlılıkları) künyenin license.components alanında.\n"),
        },
        "ORACLE_BETIK": oracle,
    }
    govde_ = f'"""{ad}: fabrika tanımı (Open Document Skills, saat çıkarılmış uyarlama). Beklenen değerler gerçek betiğin koşusundan alındı."""\n'
    govde_ += "".join(f"{k} = {v!r}\n" for k, v in t.items())
    Path(f"{ad}.py").write_text(govde_, encoding="utf-8")
    (hedef / "sozlesme.md").write_text(
        f"# {ad} sözleşmesi\n\nGörev: {i['gorev']}\n\nKaynak: https://github.com/leiverkus/open-document-skills commit {C}, "
        f"`skills/odt/scripts/{betik}.py`, `main()`; komut satırı karşılığı `{cagri}`. Kaynak dosyalar değiştirilmez.\n\n"
        f"Girdi şeması: `{json.dumps(i['girdi'], ensure_ascii=False, sort_keys=True)}`\n\n"
        f"Sonuç şeması: `{json.dumps(sonuc_sema, ensure_ascii=False, sort_keys=True)}`\n\n"
        "Uyarlama (kullanıcı kararı): saat çıktıya yazılmaz; oluşturma ve değiştirme zamanı satırları çıkarılır, arşiv tarihleri "
        f"sabitlenir.\n\nÖrnekler: yalnız kaynağın kendi testlerinden ({', '.join(testler)}; {i['ornek_yeri']}).\n", encoding="utf-8")
    return ad, len(vekt)


def _p2(tur, veri):
    r = subprocess.run(["/home/py312/bin/python", "-s", "-E", "-B", str(Path(__file__).resolve().parent / "p2/tool/main.py"), tur],
                       input=veri, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr[-1500:]
    return r.stdout.strip()


def belge_spec(spec):
    """Kaynağın create_minimal_odt betiğiyle (saat çıkarılmış) spec sözlüğünden belge üretir; Base64 döner."""
    return _p2("spec", json.dumps(spec, ensure_ascii=False))


def belge_md(markdown):
    """Kaynağın create_from_markdown betiğiyle (saat çıkarılmış) Markdown metninden belge üretir; Base64 döner."""
    return _p2("md", markdown)


def zincir(betik, odt_b64, argumanlar):
    """Bir ODT betiğini (saat çıkarılmış) belgeye uygular: argumanlar içinde girdi '{dizin}/girdi.odt', çıktı '{dizin}/cikti.odt'."""
    return _p2("zincir", json.dumps({"betik": betik, "dosyalar": {"girdi.odt": odt_b64}, "argumanlar": argumanlar}))
