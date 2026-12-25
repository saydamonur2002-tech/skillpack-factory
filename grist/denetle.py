"""grist paketleri için öz denetim (sürüm 1.0.0): Standart v3.0.0 SP01–SP08 kapılarına karşı ham satırlar yazar.

Kullanım (root, Runner bağımlılıkları kurulu python ile):
  python denetle.py <ad> <sürüm> --isci <işçi python> --test <pytest kurulu python> --agentskills <komut>
      --grist <commit çıkarımındaki sandbox/grist> --kaynak-python <kaynak ortamının python'u>
Bağımsız doğrulayıcı değildir; karar ve dış rapor üretmez.
"""
import argparse
import ast
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

import jsonschema

BURASI = Path(__file__).resolve().parent
DEPO = BURASI.parent
sys.path[:0] = [str(DEPO / "chain"), str(BURASI / "bagimlilik/rfc8785-0.1.4-py3-none-any.whl")]
import rfc8785  # noqa: E402
from skillchain.runner import Catalog, Environment, Runner  # noqa: E402

p = argparse.ArgumentParser()
for ad in ("ad", "surum"):
    p.add_argument(ad)
for ad in ("--isci", "--test", "--agentskills", "--grist", "--kaynak-python", "--onbellek"):
    p.add_argument(ad, required=True)
a = p.parse_args()
AZAMI_DOSYA, AZAMI_BAYT = 64, 1048576
ZORUNLU = ["manifest.json", "SKILL.md", "tool/main.py", "schema/input.schema.json", "schema/output.schema.json",
           "tests/vectors.json", "tests/test_contract.py", "SOURCE.md", "LICENSE", "NOTICE", "TEACHING.md"]
IZINLI = {"MIT", "BSD-2-Clause", "BSD-3-Clause", "Apache-2.0", "ISC", "PSF-2.0", "Python-2.0"}
ORTAM = {"PATH": "/usr/bin:/bin"}
sonuclar = {}


def yaz(kapi, ad, tamam, ayrinti=""):
    sonuclar.setdefault(kapi, []).append(bool(tamam))
    print(f"{kapi} {'PASS' if tamam else 'FAIL'} {ad}{' | ' + str(ayrinti) if ayrinti != '' else ''}", flush=True)


def ozet(veri):
    return hashlib.sha256(veri).hexdigest()


def cli(ham, kok, python, **ortam):
    s = subprocess.run([python, "-B", "tool/main.py"], input=ham, cwd=kok, capture_output=True, env={**ORTAM, **ortam})
    return s.returncode, s.stdout


arsiv = BURASI / "catalog" / f"{a.ad}-{a.surum}.zip"
ham_zip = arsiv.read_bytes()
sha = ozet(ham_zip)
print(f"aday={a.ad}@{a.surum} zip_sha256={sha} zip_bayt={len(ham_zip)}")
gecici = Path(tempfile.mkdtemp(prefix="denetim-", dir="/home"))
gecici.chmod(0o755)

# ---- SP01 künye, kimlik, anatomi
z = zipfile.ZipFile(arsiv)
uyeler = z.infolist()
adlar = [u.filename for u in uyeler]
yaz("SP01", "arsiv butcesi", len(uyeler) <= AZAMI_DOSYA and sum(u.file_size for u in uyeler) <= AZAMI_BAYT,
    f"dosya={len(uyeler)}/{AZAMI_DOSYA} bayt={sum(u.file_size for u in uyeler)}/{AZAMI_BAYT}")
parca = re.compile(r"^[A-Za-z0-9_][A-Za-z0-9._-]*$")
yaz("SP01", "yollar", all(n.startswith(a.ad + "/") and all(parca.match(b) and not b.endswith(".") for b in n.split("/"))
                          for n in adlar) and len({n.lower() for n in adlar}) == len(adlar) and adlar == sorted(adlar))
yaz("SP01", "zip alanlari (9.1)", all(
    u.compress_type == 0 and u.date_time == (1980, 1, 1, 0, 0, 0) and u.external_attr == 0o100644 << 16
    and u.create_system == 3 and u.create_version == 20 and u.extract_version == 20 and u.flag_bits == 0
    and not u.extra and not u.comment and not u.is_dir() and u.internal_attr == 0 for u in uyeler)
    and not z.comment and uyeler[0].header_offset == 0 and ham_zip[-22:-18] == b"PK\x05\x06")
dosyalar = {n[len(a.ad) + 1:]: z.read(n) for n in adlar}
kok = gecici / "temiz" / a.ad
for yol, veri in dosyalar.items():
    (kok / yol).parent.mkdir(parents=True, exist_ok=True)
    (kok / yol).write_bytes(veri)
standart = (DEPO / "SKILLPACK_STANDARDI-v3.0.0.md").read_text()
ek_a = json.loads(standart.split("## Ek A.")[1].split("```json")[1].split("```")[0])
ek_b = json.loads(standart.split("## Ek B.")[1].split("```json")[1].split("```")[0])
kunye = json.loads(dosyalar["manifest.json"])
hatalar = [h.message for h in jsonschema.Draft202012Validator(ek_a).iter_errors(kunye)]
yaz("SP01", "Ek A semasi", not hatalar, hatalar[:3] or "")
yaz("SP01", "zorunlu yollar", all(y in dosyalar for y in ZORUNLU), [y for y in ZORUNLU if y not in dosyalar] or "")
yaz("SP01", "JCS + LF yazimi", all(rfc8785.dumps(json.loads(dosyalar[y])) + b"\n" == dosyalar[y]
                                    for y in dosyalar if y.endswith(".json")))
on = dosyalar["SKILL.md"].decode().split("---")[1]
yaz("SP01", "ad eslesmesi", kunye["name"] == a.ad and kunye["version"] == a.surum and f"\nname: {a.ad}\n" in on)
yaz("SP01", "files_sha256", {y: ozet(v) for y, v in dosyalar.items() if y != "manifest.json"} == kunye["files_sha256"])
ana = ast.parse(dosyalar[kunye["implementation"]["path"]])
tanimlar = {d.name for d in ana.body if isinstance(d, ast.FunctionDef)}
betikler = sorted(y for y in dosyalar if y.endswith(".py") and b"__main__" in dosyalar[y]
                  and not y.startswith("references/upstream/"))
yaz("SP01", "tek giris noktasi", kunye["implementation"]["symbol"] in tanimlar and betikler == ["tool/main.py"], betikler)
kaynak = kunye["source"]
kimlikler = kunye["input_partitions"] + kunye["boundaries"] + kunye["known_edge_cases"]
bilesenler = {c["id"] for c in kunye["license"]["components"]}
vektorler = json.loads(dosyalar["tests/vectors.json"])
capraz = [
    sum(d["role"] == "code" and d["upstream_path"] == kaynak["entry_path"] for d in kaynak["files"]) == 1,
    len(set(kimlikler)) == len(kimlikler),
    all(k in dosyalar["SKILL.md"].decode() for k in kimlikler),
    all(b["component_id"] in bilesenler for b in kunye["runtime"]["dependencies"]),
    all(y in dosyalar for c in kunye["license"]["components"] for y in c["paths"] + c["texts"]),
    all(d["package_path"] in dosyalar for d in kaynak["files"]),
    all(b["path"] is None or ozet(dosyalar[b["path"]]) == b["sha256"] for b in kunye["runtime"]["dependencies"]),
    len({v["id"] for v in vektorler}) == len(vektorler) and all(set(v["covers"]) <= set(kimlikler) for v in vektorler),
    f"Kural sürümü: {a.surum}" in dosyalar["TEACHING.md"].decode(),
]
yaz("SP01", "capraz alanlar", all(capraz), capraz)
baglar = [(y, b) for y in dosyalar if y.endswith(".md") and not y.startswith("references/")
          for b in re.findall(r"\]\(([^)#]+)\)", dosyalar[y].decode()) if "://" not in b]
yaz("SP01", "yerel baglantilar", all(b in dosyalar for _, b in baglar), baglar)
cik = jsonschema.Draft202012Validator(json.loads(dosyalar["schema/output.schema.json"]))
gir = json.loads(dosyalar["schema/input.schema.json"])
jsonschema.Draft202012Validator.check_schema(gir)
ek_b["oneOf"][0]["properties"]["result"] = cik.schema["oneOf"][0]["properties"]["result"]
yaz("SP01", "semalar (5.1, Ek B)", cik.schema == ek_b and gir["type"] == "object" and gir["additionalProperties"] is False
    and all(cik.is_valid(v["expected"]) for v in vektorler))
s = subprocess.run([a.agentskills, "validate", str(kok)], capture_output=True, text=True)
yaz("SP01", "Agent Skills dogrulayicisi", s.returncode == 0, s.stdout.strip().replace(str(gecici), "<gecici>"))

# ---- SP02 köken ve gerçek bağlama (bayt karşılaştırması: paket <-> GitHub commit nesneleri, bu koşuda yeniden alınır)
onbellek = Path(a.onbellek)  # bu denetim koşusunda GitHub ve PyPI'dan bir kez alınan baytlar
git = ["git", "-C", str(onbellek / "git")]
assert (onbellek / "git").is_dir() and (onbellek / "pypi").is_dir()
alinan = subprocess.run([*git, "rev-parse", "FETCH_HEAD"], capture_output=True, text=True).stdout.strip()
yaz("SP02", "commit", alinan == kaynak["commit"], alinan)
for d in kaynak["files"]:
    veri = subprocess.run([*git, "cat-file", "blob", f"{alinan}:{d['upstream_path']}"], capture_output=True).stdout
    yaz("SP02", f"baytlar {d['upstream_path']}", ozet(veri) == d["sha256"] == ozet(dosyalar[d["package_path"]]), d["sha256"][:16])
giris = dosyalar["references/upstream/" + kaynak["entry_path"]]
yaz("SP02", "kaynak sembolu tanimli", kaynak["symbol"] in {d.name for d in ast.parse(giris).body if isinstance(d, ast.FunctionDef)})
def ust_adlar(veri):
    adlar_ = set()
    for d_ in ast.parse(veri).body:
        if isinstance(d_, (ast.FunctionDef, ast.ClassDef)):
            adlar_.add(d_.name)
        elif isinstance(d_, ast.Assign):
            adlar_ |= {h.id for h in d_.targets if isinstance(h, ast.Name)}
        elif isinstance(d_, (ast.Import, ast.ImportFrom)):
            adlar_ |= {n.asname or n.name.split(".")[0] for n in d_.names}
    return adlar_


baglanan = {}
for dugum in ast.walk(ana):
    if isinstance(dugum, ast.Call) and getattr(dugum.func, "id", "") == "_tanimla" and isinstance(dugum.args[0], ast.Constant):
        baglanan[ast.literal_eval(dugum.args[0])] = set(ast.literal_eval(dugum.args[1]))
for dugum in ana.body:
    if isinstance(dugum, ast.Assign) and getattr(dugum.targets[0], "id", "") == "TANIMLAR":
        baglanan.update({dosya: set(adlar_) for dosya, adlar_ in ast.literal_eval(dugum.value)})
ust = "references/upstream/" + str(Path(kaynak["entry_path"]).parent) + "/"
yaz("SP02", "baglanan tanimlar kaynakta", all(
    adlar_ <= ust_adlar(dosyalar[ust + dosya])
    for dosya, adlar_ in baglanan.items()) and kaynak["symbol"] in baglanan.get(Path(kaynak["entry_path"]).name, ()),
    {k: sorted(v) for k, v in baglanan.items()})
yaz("SP02", "main.py baska hesap tanimlamiyor", tanimlar <= {"_tanimla", "_sum", "_sembol", "run", "_tekil", "_hata", "main"}, sorted(tanimlar))

# ---- SP03 lisans, bütünlük, veri izi
yaz("SP03", "izinli lisanslar", all(set(c["effective_spdx"]) <= IZINLI for c in kunye["license"]["components"] if c["scope"] == "skill"))
for b in kunye["runtime"]["dependencies"]:  # bağımlılık kilidi: PyPI'dan bu koşuda yeniden alınan dağıtımın özeti
    veri = (onbellek / "pypi" / b["distribution"]).read_bytes()
    depo = BURASI / "bagimlilik" / b["distribution"]
    yaz("SP03", f"kilit {b['distribution']}", ozet(veri) == b["sha256"] and b["path"] is None
        and (b["scope"] == "test" or depo.read_bytes() == veri), b["scope"])
yaz("SP03", "pakette bagimlilik kopyasi yok", not any(y.startswith(("vendor/", "tool/")) and y != "tool/main.py" for y in dosyalar))
yaz("SP03", "LICENSE ve NOTICE", b"MIT License" in dosyalar["LICENSE"] and b"Skillpack contributors" in dosyalar["LICENSE"]
    and all(c["id"].encode() in dosyalar["NOTICE"] for c in kunye["license"]["components"])
    and dosyalar["licenses/grist-core-NOTICE.txt"].decode().splitlines()[1].strip() in dosyalar["NOTICE"].decode())
iz = re.compile(rb"[\w.+-]+@[\w-]+\.[\w.]+|/home/|/root/|/tmp/|/Users/|claude\.ai|session_|chatgpt|ghp_|sk-[A-Za-z0-9]{8}", re.I)
birinci = [y for y in dosyalar if not y.startswith(("references/", "licenses/", "vendor/"))]
bulgu = {y: sorted({m.decode() for m in iz.findall(dosyalar[y])}) for y in birinci if iz.search(dosyalar[y])}
yaz("SP03", "kisisel veri / kimlik bilgisi taramasi (birinci taraf dosyalar)", not bulgu, bulgu or f"{len(birinci)} dosya")

# ---- SP04 ortam, taşınabilirlik, yalıtım
ilk = next(v for v in vektorler if v["expected_exit"] == 0)
ornek, ornek_yanit = rfc8785.dumps(ilk["input"]), rfc8785.dumps(ilk["expected"]) + b"\n"
s = subprocess.run(["sha256sum", "-c", "--quiet", "SHA256SUMS"], cwd=BURASI / "bagimlilik", capture_output=True)
kurulu = subprocess.run([a.isci, "-I", "-c", "import importlib.metadata as m, json; print(json.dumps({d.metadata['Name']: d.version for d in m.distributions()}, sort_keys=True))"],
                        capture_output=True, text=True).stdout.strip()
calisma = {b["name"]: b["version"] for b in kunye["runtime"]["dependencies"] if b["scope"] == "runtime"}
yaz("SP04", "isci ortami = bagimlilik klasoru (ozetler tutuyor, yalniz bildirilen dagitimlar kurulu)",
    s.returncode == 0 and json.loads(kurulu) == calisma, kurulu)
s = subprocess.run(["unshare", "--net", "--", a.isci, "-B", "tool/main.py"], input=ornek, cwd=kok, capture_output=True, env=ORTAM)
yaz("SP04", "temiz cikarim, agsiz, isci ortamiyla SKILL.md ornegi", (s.returncode, s.stdout) == (0, ornek_yanit), s.stdout.decode().strip())
yaz("SP04", "ornek SKILL.md icinde", ornek.decode() in dosyalar["SKILL.md"].decode() and ornek_yanit.decode().strip() in dosyalar["SKILL.md"].decode())
try:
    olcum = Environment(a.isci).check_isolation()["yalitim"]
except Exception as hata:  # RunnerError
    olcum = {"hata": getattr(hata, "code", repr(hata))}
yaz("SP04", "Runner kafes olcumu (ag, dosya sistemi, yetki, surec siniri)", olcum and all(v is True for v in olcum.values()),
    f"{sum(v is True for v in olcum.values())}/{len(olcum)}")

# ---- SP05 CLI ve görev doğruluğu
kopya = gecici / "pytest" / a.ad
shutil.copytree(kok, kopya)
s = subprocess.run([a.test, "-B", "-m", "pytest", "-q", "-p", "no:cacheprovider", "tests/test_contract.py"], cwd=kopya,
                   capture_output=True, text=True, env=ORTAM)
yaz("SP05", "adayin pytest dosyasi", s.returncode == 0 and "skipped" not in s.stdout and "xfail" not in s.stdout, s.stdout.strip().splitlines()[-1])
for v in vektorler:
    beklenen = (v["expected_exit"], rfc8785.dumps(v["expected"]) + b"\n")
    yaz("SP05", f"vektor {v['id']} ({v['case']}, {v['oracle']['kind']})", cli(rfc8785.dumps(v["input"]), kok, a.isci) == beklenen,
        beklenen[1].decode().strip())
yaz("SP05", "oracle ozetleri envanterde", all(v["oracle"]["sha256"] in (None, *kunye["files_sha256"].values()) for v in vektorler))
if (BURASI / "paketler" / a.ad / "ornekler.json").exists():  # elle yazılan paket: gerçek sembol bu koşuda yeniden çağrılır
    s = subprocess.run([sys.executable, str(BURASI / "oracle.py"), a.ad, "--grist", a.grist, "--python", a.kaynak_python, "--karsilastir"],
                       capture_output=True, text=True)
    kiyas = s.stdout.strip().splitlines()[-1]
else:  # üretilen paketler: hepsi.py --karsilastir bu denetim koşusunda bir kez çalıştırılır, çıktısı önbellektedir
    kiyas = (onbellek / "hepsi-kiyas.txt").read_text().strip().splitlines()[-1]
uretilen = json.loads((BURASI / "paketler" / a.ad / "tests/vectors.json").read_bytes()) == vektorler
yaz("SP05", "gercek upstream sembol kosusu = paketteki beklenenler", kiyas.startswith("KIYAS: ayni") and uretilen, kiyas)
turler = {v["oracle"]["kind"] for v in vektorler}
duzey = "sozlesme" if "independent" not in turler else "kismi/bagimsiz"
yaz("SP05", "truth_level yeniden hesap", duzey == kunye["truth_level"], f"{sorted(turler)} -> {duzey}")

# ---- SP06 belirlenimcilik
baska = gecici / "baska yol" / a.ad
shutil.copytree(kok, baska)
for v in [v for v in vektorler if v["case"] == "typical"][:3] + [vektorler[-1]]:
    ham = rfc8785.dumps(v["input"])
    cevaplar = {cli(ham, kok, a.isci), cli(ham, kok, a.isci), cli(ham, baska, a.isci),
                cli(ham, kok, a.isci, TZ="Asia/Tokyo", LC_ALL="tr_TR.UTF-8"), cli(ham, kok, a.isci, PYTHONHASHSEED="12345"),
                cli(b" \n" + json.dumps(v["input"], indent=3).encode() + b"\n", kok, a.isci)}
    yaz("SP06", f"{v['id']}: 6 kosu tek yanit", len(cevaplar) == 1, ozet(next(iter(cevaplar))[1])[:16])

# ---- SP07 gerçek Skill Runner çağrısı (§7.2.5); Runner koduna dokunulmaz
sema_disi = next(v for v in vektorler if "schema/input.schema.json" in v["oracle"]["reference"])
kural = next((v for v in vektorler if v["expected_exit"] == 2 and "schema/input.schema.json" not in v["oracle"]["reference"]), None)
bekle = {ilk["id"]: (0, 1), sema_disi["id"]: (2, 0), **({kural["id"]: (2, 1)} if kural else {})}
with Runner(Catalog(BURASI / "catalog"), Environment(a.isci)) as r:
    for kimlik in bekle:
        v = next(v for v in vektorler if v["id"] == kimlik)
        ham, once = rfc8785.dumps(v["input"]), r.workers_started
        cikis, govde = r.call(a.ad, a.surum, sha, ham)
        ayni = (cikis, govde) == cli(ham, kok, a.isci) == (v["expected_exit"], rfc8785.dumps(v["expected"]) + b"\n")
        yaz("SP07", f"Runner {kimlik}", (cikis, r.workers_started - once) == bekle[kimlik] and ayni,
            f"cikis={cikis} isci={r.workers_started - once} dogrudan_ayni={ayni} {govde.decode().strip()}")
if not kural:
    print("SP07 SKIP paketin kendi alan kurali icin kaynakta ornek yok")
print("SP07 NOT Runner surumunun 7.4 uyumluluk kaniti ve yayin kaydi bu denetimin disindadir.")

# ---- SP08 yeniden üretim: fabrika girdileri iki ayrı dizine kopyalanır, her birinde üretilir
ozetler = []
for n in (1, 2):
    hedef = gecici / f"uretim-{n}" / "grist"
    shutil.copytree(BURASI, hedef, ignore=shutil.ignore_patterns("catalog", "kanit", "__pycache__", ".pytest_cache", "grist-*") if False else (lambda dizin, adlar_: [x for x in adlar_ if x in ("catalog", "kanit", "__pycache__", ".pytest_cache") or (Path(dizin).name == "paketler" and x != a.ad)]))
    subprocess.run([sys.executable, "-B", "uret.py", a.ad], cwd=hedef, check=True, capture_output=True)
    ozetler.append(ozet((hedef / "catalog" / arsiv.name).read_bytes()))
yaz("SP08", "iki bagimsiz uretim = test edilen ZIP", ozetler == [sha, sha], ozetler)

shutil.rmtree(gecici)
print("OZET " + " ".join(f"{k}={'PASS' if all(v) else 'FAIL'}({sum(v)}/{len(v)})" for k, v in sonuclar.items()))
