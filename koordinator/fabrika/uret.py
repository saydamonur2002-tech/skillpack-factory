"""Fabrika: tanımlardan Skillpack 3.0.0 function paketleri üretir, denetler, kataloğa koyar,
arşivi (arsiv.jsonl) kurar ve en son eşleştirici paketini arşiv anlık görüntüsüyle üretir.

Kanıtlayamadığı kapıyı PASS yazmaz. SP04–SP07 deponun kafesinde (chain/skillchain/kafes.py)
ölçülür; kök yetkisi, cgroup veya çevrimdışı wheel deposu yoksa BLOCKED kalır. Usta onayı ve
imza (SP09) her zaman BLOCKED: bunları kimse adına üretmeyiz.
Çalıştırma (kök): SKILLPACK_WHEELS=<wheel dizini> .dogrulayici/bin/python fabrika/uret.py
"""
import ast
import copy
import datetime
import hashlib
import json
import os
import platform
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

import jsonschema
import yaml
from skills_ref.validator import validate as agent_skills_dogrula

KOK = Path(__file__).resolve().parent.parent
FAB = KOK / "fabrika"
sys.path.insert(0, str(FAB))
import eslestirici  # noqa: E402
import tanimlar  # noqa: E402
import yalitim  # noqa: E402

sys.path.insert(0, str(KOK.parent / "chain"))
from skillchain.sozlesme import Dogrulayici, desenleri_denetle  # noqa: E402


def desteklenmeyen_oge(desen):
    """Paket şablonunun girdi katmanı (sablon/main.py `ecma`) ECMA-262'nin bir alt kümesini çevirir:
    `.`, `\\s`, `\\S`, `\\b`, `\\B` kapsam dışıdır. Varsa ilkini döner (karakter sınıfı içi `.` serbest)."""
    i, sinif = 0, False
    while i < len(desen):
        c = desen[i]
        if c == "\\":
            if not sinif and desen[i + 1:i + 2] in ("s", "S", "b", "B"):
                return desen[i:i + 2]
            i += 2
            continue
        if c == "[":
            sinif = True
        elif c == "]":
            sinif = False
        elif c == "." and not sinif:
            return "."
        i += 1
    return None

STANDART, URETICI, DOGRULAYICI = "3.0.0", "0.1.0", "0.1.0"
ORTAM_PY = KOK / ".ortam" / "bin" / "python"
DOG_PY = KOK / ".dogrulayici" / "bin" / "python"
RUNNER = KOK / "runner" / "skill_runner.py"
KATALOG, RAPOR = KOK / "katalog", KOK / "raporlar"
OLCUM = UYUM = None  # main() bir kez ölçer
BUTCE = {"azami_dosya": 256, "azami_toplam_bayt": 8 * 1024 * 1024}
NORM = {ad: json.loads((FAB / "normatif" / f"{ad}.schema.json").read_text("utf-8"))
        for ad in ("ek_a_manifest", "ek_b_cikti_sablonu", "ek_c_runner_hata")}
YOL_RE = re.compile(r"^[A-Za-z0-9_][A-Za-z0-9._-]*$")
DESTEKLENEN_ANAHTAR = {"$schema", "type", "properties", "required", "additionalProperties", "items",
                       "maxItems", "minItems", "maxLength", "minLength", "minimum", "maximum", "enum",
                       "pattern", "propertyNames", "minProperties", "maxProperties", "description", "default"}
# Test ortamı kilidi: çevrimdışı wheel'lar, sürüm + dağıtım SHA-256 (§3 runtime)
TEST_KILIDI = [
    ("iniconfig", "2.3.1", "iniconfig-2.3.1-py3-none-any.whl",
     "9121e2c1fdb355232495be3194c8dfe87ccc2d5dee45947b78e68f499790d7a7", "MIT", ["MIT"]),
    ("packaging", "26.4", "packaging-26.4-py3-none-any.whl",
     "81383611a09c1bc0b08b76e0fd5829d7c6824c65b27a6aee339da133f4233ea2", "Apache-2.0 OR BSD-2-Clause", ["BSD-2-Clause"]),
    ("pluggy", "1.7.0", "pluggy-1.7.0-py3-none-any.whl",
     "7dd7b0d8832ba3cb632c306926ded123429211b83641b35dc5c41ad2d34f9bec", "MIT", ["MIT"]),
    ("pytest", "8.3.4", "pytest-8.3.4-py3-none-any.whl",
     "50e16d954148559c9a74109af1eaf0c945ba2d8f30f0a3d3335edde19788b6f6", "MIT", ["MIT"]),
]
MIT = """MIT License

Copyright (c) Skillpack contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

Third-party licenses: this package contains no third-party material, so it has
no licenses/ directory. Test-environment components are recorded in
manifest.json under license.components with scope "environment".
"""


# ======================================================================= yardımcılar
def jcs(v):
    if v is None:
        return "null"
    if v is True:
        return "true"
    if v is False:
        return "false"
    if isinstance(v, int):
        assert abs(v) <= 2 ** 53 - 1
        return str(v)
    if isinstance(v, str):
        return json.dumps(v, ensure_ascii=False)
    if isinstance(v, list):
        return "[" + ",".join(jcs(x) for x in v) + "]"
    if isinstance(v, dict):
        return "{" + ",".join(json.dumps(k, ensure_ascii=False) + ":" + jcs(v[k])
                              for k in sorted(v, key=lambda k: k.encode("utf-16-be"))) + "}"
    raise TypeError(type(v))


def jcs_dosya(v):
    return (jcs(v) + "\n").encode("utf-8")


def sha(b):
    return hashlib.sha256(b).hexdigest()


def simdi():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sozluk_carpim(sozluk, ad):
    ad = sozluk["takma_adlar"].get(ad, ad)
    n = 1
    for o in sozluk["etiketler"][ad]:
        n *= sozluk["ozellikler"][o]
    return n


def ortam_python_surumu():
    return subprocess.run([str(ORTAM_PY), "-c", "import platform;print(platform.python_version())"],
                          capture_output=True, text=True, check=True).stdout.strip()


# ======================================================================= paket üretimi
def gercek_dogruluk(vektorler, siniflar, sinirlar, uclar):
    bagimsiz = set()
    for x in vektorler:
        if x["_hesap"]:
            bagimsiz.update(x["covers"])
    gerekli = set(siniflar) | set(sinirlar) | set(uclar)
    if gerekli <= bagimsiz:
        return "bagimsiz"
    return "kismi" if bagimsiz else "sozlesme"


def paket_dosyalari(t, py_surum, ek_dosyalar=None):
    ad, sembol = t["ad"], t["sembol"]
    sablon = (FAB / "sablon" / "main.py").read_text("utf-8")
    main = (sablon.replace("@@AD@@", ad).replace("@@GOREV@@", t["gorev"])
            .replace("@@ISLEV@@", t["kod"]).replace("@@SEMBOL@@", sembol))
    girdi_sema = {"$schema": "https://json-schema.org/draft/2020-12/schema", "type": "object",
                  "additionalProperties": False, "required": sorted(t["zorunlu"]), "properties": t["girdi"]}
    cikti_sema = copy.deepcopy(NORM["ek_b_cikti_sablonu"])
    cikti_sema["oneOf"][0]["properties"]["result"] = t["sonuc"]
    if t.get("defs"):
        cikti_sema["$defs"] = t["defs"]

    # elle hesap kanıtı ve vektörler
    satir = [f"# Elle hesap kanıtı: {ad} {tanimlar.SURUM}", "",
             "Bu dosyadaki beklenen değerler paket kodu çalıştırılmadan, aşağıdaki akıl yürütmeyle yazılmıştır.",
             "Sözleşme vektörleri (INVALID_INPUT) burada yer almaz; dayanakları standardın §5.1–§5.2 maddesi ve girdi şemasıdır.", ""]
    for x in t["vektorler"]:
        if x["_hesap"]:
            girdi = jcs(x["input"])
            satir += [f"## {x['id']}", "", "Girdi: `" + (girdi if len(girdi) <= 160 else girdi[:120] + " …`(kısaltıldı)") + ("`" if len(girdi) <= 160 else ""),
                      "", f"Hesap: {x['_hesap']}", ""]
    elle = "\n".join(satir).encode("utf-8")
    vektorler = []
    for x in t["vektorler"]:
        y = {k: x[k] for k in ("id", "case", "covers", "input", "expected", "expected_exit")}
        y["oracle"] = ({"kind": "independent", "reference": f"{ad} {tanimlar.SURUM} tests/oracle/elle-hesap.md#{x['id']}",
                        "sha256": sha(elle)} if x["_hesap"] else
                       {"kind": "contract", "reference": "Skillpack standardi 3.0.0 §5.1-§5.2 ve schema/input.schema.json",
                        "sha256": None})
        vektorler.append(y)
    dogruluk = gercek_dogruluk(t["vektorler"], t["siniflar"], t["sinirlar"], t["uclar"])

    gecerli = next(x for x in t["vektorler"] if x["case"] == "typical")
    gecersiz = next(x for x in t["vektorler"] if x["case"] == "invalid")
    for x in (gecerli, gecersiz):
        assert "'" not in jcs(x["input"])

    def kimlik_listesi(baslik, d):
        if not d:
            return [f"### {baslik}", "", f"Yok. Gerekçe: {t.get('gerekce_bos', 'uygulanmaz')}", ""]
        return [f"### {baslik}", ""] + [f"- `{k}`: {d[k]}" for k in sorted(d)] + [""]

    skill = [
        "---", f"name: {ad}", f"description: {json.dumps(t['aciklama'], ensure_ascii=False)}", "---", "",
        f"# {ad}", "", "## Görev", "", t["gorev"], "",
        "## Girdi ve çıktı", "",
        "- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)",
        "- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)", ""]
    skill += [f"- `{k}`: {t['girdi'][k].get('description', t['girdi'][k].get('type', 'JSON'))}"
              + (f" Varsayılan: `{jcs(t['girdi'][k]['default'])}`." if "default" in t["girdi"][k] else "")
              for k in sorted(t["girdi"])]
    skill += ["", "Birimler: uzunluklar Unicode kod noktası, öğe sayıları adettir. Saat dilimi, yerel ayar ve "
              "ondalık sayı kullanılmaz; yuvarlama yoktur.", "",
              "## Önkoşullar", "", f"Linux x86_64 üzerinde Python {py_surum}. Çalışma zamanı bağımlılığı yoktur. Ağ kullanılmaz.", "",
              "## Kapsam kimlikleri", ""]
    skill += kimlik_listesi("Girdi sınıfları", t["siniflar"]) + kimlik_listesi("Sınırlar", t["sinirlar"]) \
        + kimlik_listesi("Bilinen uç durumlar", t["uclar"])
    skill += ["## Kurallar", ""] + [f"- {k}" for k in t["kurallar"]] + ["",
              "## Hata davranışı", "",
              "| Çıkış | `error.code` | Koşul |", "| --- | --- | --- |",
              "| 0 | — | Başarı, `{\"ok\":true,\"result\":…}` |",
              "| 2 | `INPUT_TOO_LARGE` | Girdi 65.536 baytı aştı. |",
              "| 2 | `INVALID_JSON` | UTF-8/JSON bozuk, BOM, yinelenen anahtar veya desteklenmeyen sayı. |",
              "| 2 | `INVALID_INPUT` | Kök nesne, şema veya belgelenmiş alan kuralı sağlanmadı. |",
              "| 3 | `INTERNAL_ERROR` | İşlev tamamlanamadı. |", "",
              f"## Geçerli çağrı örneği (vektör `{gecerli['id']}`)", "",
              "Paket kökünde, nesneyi stdin'e yazıp kapatın; stdout ile çıkış kodunu birlikte okuyun:", "",
              "```sh", f"printf '%s' '{jcs(gecerli['input'])}' | python -B tool/main.py; echo \"çıkış: $?\"", "```", "",
              "Beklenen stdout (çıkış 0):", "", "```json", jcs(gecerli["expected"]), "```", "",
              f"## Geçersiz çağrı örneği (vektör `{gecersiz['id']}`)", "",
              "```sh", f"printf '%s' '{jcs(gecersiz['input'])}' | python -B tool/main.py; echo \"çıkış: $?\"", "```", "",
              "Beklenen stdout (çıkış 2):", "", "```json", jcs(gecersiz["expected"]), "```", ""]

    kaynak = [f"# Kaynak kaydı: {ad} {tanimlar.SURUM}", "",
              "- Uygulama türü: `original` (`source: null`).",
              f"- Çalışan sembol: `tool/main.py` içindeki `{sembol}`; her çağrıda `main()` tarafından yürütülür.",
              f"- Görev tanımı: {t['gorev']}",
              "- Doğruluk referansı: [tests/oracle/elle-hesap.md](tests/oracle/elle-hesap.md). Beklenen değerler "
              "paket kodu çalıştırılmadan elle yazıldı; hata vektörleri yazılı sözleşmeye dayanır.",
              "- Referans davranışın yeniden üretimi: elle hesap dosyasındaki her başlık bir vektör kimliğidir; "
              "`python -B -m pytest tests/test_contract.py` vektörleri gerçek CLI üzerinde çalıştırır.",
              "- Üçüncü taraf bileşen: pakette yok. Test ortamı (scope `environment`): "
              + ", ".join(f"{n} {s}" for n, s, *_ in TEST_KILIDI) + "; çevrimdışı wheel, sürüm ve SHA-256 ile sabit.",
              "- `packaging` için `Apache-2.0 OR BSD-2-Clause` ifadesinden `BSD-2-Clause` dalı seçildi: "
              "izin listesinde, atıf dışında ek koşul getirmeyen dal.",
              "- Değişiklik: yok (özgün uygulama)."]
    if ek_dosyalar:
        kaynak.append("- `assets/` altındaki dosyalar birinci taraf veridir (MIT), SHA-256 ile `files_sha256` içinde bağlıdır.")
    ornek = [f"- `{x['id']}`: `{jcs(x['input'])}` → `{jcs(x['expected'])}`" for x in t["vektorler"]
             if len(jcs(x["input"])) + len(jcs(x["expected"])) <= 400]
    ogretim = [f"# Öğretim kaydı: {ad}", "", f"Kural sürümü: {tanimlar.SURUM}", "",
               "## Uygulanan iş kuralları", ""] + [f"- {k}" for k in t["kurallar"]] + [
               "", "## Sınırlar", ""] + ([f"- `{k}`: {v}" for k, v in sorted(t["sinirlar"].items())] or
                                         [f"- Yok. Gerekçe: {t.get('gerekce_bos', 'uygulanmaz')}"]) + [
               "", "## Vektör kimliğiyle bağlı örnekler", ""] + ornek + [
               "", "Uzun girdili vektörler yalnız kimlikleriyle `tests/vectors.json` içindedir.", ""]

    d = {
        "tool/main.py": main.encode("utf-8"),
        "schema/input.schema.json": jcs_dosya(girdi_sema),
        "schema/output.schema.json": jcs_dosya(cikti_sema),
        "tests/vectors.json": jcs_dosya(vektorler),
        "tests/test_contract.py": (FAB / "sablon" / "test_contract.py").read_bytes(),
        "tests/oracle/elle-hesap.md": elle,
        "SKILL.md": "\n".join(skill).encode("utf-8"),
        "SOURCE.md": ("\n".join(kaynak) + "\n").encode("utf-8"),
        "TEACHING.md": "\n".join(ogretim).encode("utf-8"),
        "LICENSE": MIT.encode("utf-8"),
        "NOTICE": (f"{ad} {tanimlar.SURUM}\nBirinci taraf: Skillpack contributors, MIT (LICENSE).\n"
                   "Üçüncü taraf malzeme: Bu pakette üçüncü taraf malzeme bulunmaz.\n"
                   "Değişiklik kaydı: özgün uygulama; upstream değişikliği yoktur.\n").encode("utf-8"),
    }
    d.update(ek_dosyalar or {})
    manifest = {
        "standard_version": STANDART, "profile": "function", "name": ad, "version": tanimlar.SURUM,
        "author": "Skillpack contributors",
        "implementation": {"kind": "original", "path": "tool/main.py", "symbol": sembol},
        "source": None,
        "license": {"first_party": "MIT", "components": [
            {"id": n, "scope": "environment", "declared_expression": bildirilen, "effective_spdx": etkin,
             "paths": [], "texts": []} for n, s, dagitim, h, bildirilen, etkin in TEST_KILIDI]},
        "runtime": {"python": py_surum, "platform": "linux-x86_64", "dependencies": [
            {"name": n, "version": s, "scope": "test", "distribution": dagitim, "sha256": h, "path": None,
             "component_id": n} for n, s, dagitim, h, *_ in TEST_KILIDI]},
        "limits": {"input_bytes": 65536, "wall_ms": 10000, "cpu_ms": 10000, "memory_bytes": 268435456,
                   "processes": 1, "output_bytes": 65536},
        "input_partitions": sorted(t["siniflar"]), "boundaries": sorted(t["sinirlar"]),
        "known_edge_cases": sorted(t["uclar"]), "truth_level": dogruluk, "usta_onayi": "pending", "bolge": [],
        "denetim": {"producer_version": URETICI, "validator_version": DOGRULAYICI},
        "files_sha256": {yol: sha(b) for yol, b in d.items()},
    }
    d["manifest.json"] = jcs_dosya(manifest)
    return d


# ======================================================================= deterministik ZIP (§9.1)
def zip_yaz(ad, dosyalar, hedef):
    with zipfile.ZipFile(hedef, "w", zipfile.ZIP_STORED) as z:
        for yol in sorted(dosyalar, key=lambda p: f"{ad}/{p}".encode("ascii")):
            zi = zipfile.ZipInfo(f"{ad}/{yol}", date_time=(1980, 1, 1, 0, 0, 0))
            zi.compress_type, zi.create_system = zipfile.ZIP_STORED, 3
            zi.create_version = zi.extract_version = 20
            zi.external_attr, zi.flag_bits, zi.internal_attr = 0o100644 << 16, 0, 0
            z.writestr(zi, dosyalar[yol])


def zip_denetle(yol, ad):
    """Güvenli arşiv ön denetimi. Hata listesi döner."""
    h, ham = [], Path(yol).read_bytes()
    if not ham.startswith(b"PK\x03\x04"):
        h.append("ön ek veri")
    with zipfile.ZipFile(yol) as z:
        if z.comment:
            h.append("arşiv yorumu")
        bilgiler = z.infolist()
        if len(bilgiler) > BUTCE["azami_dosya"] or sum(i.file_size for i in bilgiler) > BUTCE["azami_toplam_bayt"]:
            h.append("bütçe aşımı")
        adlar = [i.filename for i in bilgiler]
        if adlar != sorted(adlar, key=lambda s: s.encode("ascii")):
            h.append("ASCII bayt sırası değil")
        if len({a.lower() for a in adlar}) != len(adlar):
            h.append("büyük/küçük harf duyarsız çakışma")
        klasorler = {"/".join(a.split("/")[:k]) for a in adlar for k in range(1, a.count("/") + 1)}
        if klasorler & set(adlar):
            h.append("dosya/dizin çakışması")
        for i in bilgiler:
            p = i.filename.split("/")
            if p[0] != ad or len(p) < 2 or i.is_dir():
                h.append(f"kök/dizin girdisi: {i.filename}")
            if not all(YOL_RE.match(c) and not c.endswith(".") for c in p):
                h.append(f"yol bileşeni: {i.filename}")
            if any(c in ("__pycache__", ".git") or c.endswith(".pyc") for c in p):
                h.append(f"yasak dosya: {i.filename}")
            ozellik = (i.compress_type, i.date_time, i.create_system, i.create_version, i.extract_version,
                       i.flag_bits, i.internal_attr, i.external_attr >> 16, i.extra, i.comment,
                       i.volume)
            if ozellik != (0, (1980, 1, 1, 0, 0, 0), 3, 20, 20, 0, 0, 0o100644, b"", b"", 0):
                h.append(f"ZIP alanı: {i.filename} {ozellik}")
            # yerel başlık merkezi dizinle eşleşmeli
            yb = struct.unpack("<4sHHHHHIIIHH", ham[i.header_offset:i.header_offset + 30])
            yerel_ad = ham[i.header_offset + 30:i.header_offset + 30 + yb[9]].decode("ascii")
            if (yb[0], yb[1], yb[2], yb[3], yb[6], yb[7], yb[8], yb[10], yerel_ad) != (
                    b"PK\x03\x04", 20, 0, 0, i.CRC, i.compress_size, i.file_size, 0, i.filename):
                h.append(f"yerel başlık uyuşmazlığı: {i.filename}")
        if z.testzip() is not None:
            h.append("CRC hatası")
    return h


def guvenli_cikar(yol, hedef):
    hedef = Path(hedef).resolve()
    with zipfile.ZipFile(yol) as z:
        for i in z.infolist():
            cikis = (hedef / i.filename).resolve()
            if hedef not in cikis.parents:
                raise ValueError("kök dışına çıkış")
            veri = z.read(i)
            if len(veri) != i.file_size:
                raise ValueError("boyut uyuşmazlığı")
            cikis.parent.mkdir(parents=True, exist_ok=True)
            cikis.write_bytes(veri)
    return hedef


# ======================================================================= kapılar
class Kapilar:
    def __init__(self, ad):
        self.ad, self.sonuc = ad, {}
        self.kanit_dizini = RAPOR / "kanit" / f"{ad}-{tanimlar.SURUM}"
        self.kanit_dizini.mkdir(parents=True, exist_ok=True)

    def yaz(self, kimlik, durum, neden, kanit_metni=None):
        kanit = []
        if kanit_metni is not None:
            yol = self.kanit_dizini / f"{kimlik}.txt"
            yol.write_text(kanit_metni, "utf-8")
            kanit = [{"path": str(yol.relative_to(RAPOR)), "sha256": sha(yol.read_bytes())}]
        assert durum != "PASS" or kanit, "PASS için kanıt zorunlu"
        self.sonuc[kimlik] = {"status": durum, "reason": neden, "evidence": kanit}

    def karar(self):
        d = [self.sonuc[f"SP0{i}"]["status"] for i in range(1, 10)]
        if "FAIL" in d:
            return "REJECTED"
        if "BLOCKED" in d[:8]:
            return "BLOCKED"
        return "TECHNICALLY_ACCEPTED" if d[8] == "BLOCKED" else "RELEASE_READY"


def _yinelenen_anahtarsiz_yaml(metin):
    class Yukleyici(yaml.SafeLoader):
        pass

    def esle(yukleyici, dugum):
        anahtarlar = [yukleyici.construct_object(k) for k, _ in dugum.value]
        if len(anahtarlar) != len(set(anahtarlar)):
            raise ValueError("yinelenen YAML anahtarı")
        return yukleyici.construct_mapping(dugum)
    Yukleyici.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, esle)
    return yaml.load(metin, Loader=Yukleyici)


def sema_anahtarlari(s, yol="$"):
    h = []
    if isinstance(s, dict):
        for k, x in s.items():
            if k not in DESTEKLENEN_ANAHTAR and not yol.endswith("properties"):
                h.append(f"{yol}.{k}")
            h += sema_anahtarlari(x, f"{yol}.{k}")
    return h


def desenler(s):
    if isinstance(s, dict):
        for k, x in s.items():
            if k == "pattern" and isinstance(x, str):
                yield x
            else:
                yield from desenler(x)
    elif isinstance(s, list):
        for x in s:
            yield from desenler(x)


def sp01(kok, zip_yolu, ad):
    h, n = zip_denetle(zip_yolu, ad), []
    m = json.loads((kok / "manifest.json").read_text("utf-8"))
    h += [f"Ek A: {e.message}" for e in jsonschema.Draft202012Validator(NORM["ek_a_manifest"]).iter_errors(m)]
    n.append(f"bütçe: {jcs(BUTCE)}")
    for yol in ["manifest.json", "SKILL.md", "tool/main.py", "schema/input.schema.json", "schema/output.schema.json",
                "tests/vectors.json", "tests/test_contract.py", "SOURCE.md", "LICENSE", "NOTICE", "TEACHING.md"]:
        if not (kok / yol).is_file():
            h.append(f"zorunlu yol yok: {yol}")
    for yasak in ("main.py", "scripts/main.py"):
        if (kok / yasak).exists():
            h.append(f"ikinci giriş noktası: {yasak}")
    for yol in ("manifest.json", "schema/input.schema.json", "schema/output.schema.json", "tests/vectors.json"):
        b = (kok / yol).read_bytes()
        if b != jcs_dosya(json.loads(b)):
            h.append(f"JCS+LF değil: {yol}")
    skill = (kok / "SKILL.md").read_text("utf-8")
    on = _yinelenen_anahtarsiz_yaml(skill.split("---")[1])
    if not (m["name"] == on.get("name") == kok.name == ad):
        h.append("ad uyuşmazlığı")
    if not re.search(r'^description: ".*"$', skill.split("---")[1], re.M):
        h.append("description tek satır tırnaklı değil")
    h += [f"Agent Skills: {e}" for e in agent_skills_dogrula(kok)]
    if not (kok / m["implementation"]["path"]).is_file():
        h.append("implementation.path yok")
    tum = {str(p.relative_to(kok)) for p in kok.rglob("*") if p.is_file()} - {"manifest.json"}
    if tum != set(m["files_sha256"]):
        h.append("files_sha256 kapsamı eksik/fazla")
    listeler = [m["input_partitions"], m["boundaries"], m["known_edge_cases"]]
    if any(x != sorted(x) for x in listeler) or len(sum(listeler, [])) != len(set(sum(listeler, []))):
        h.append("kapsam kimlikleri sırasız veya birden çok listede")
    gs = json.loads((kok / "schema/input.schema.json").read_text("utf-8"))
    cs = json.loads((kok / "schema/output.schema.json").read_text("utf-8"))
    if gs.get("$schema") != NORM["ek_a_manifest"]["$schema"] or cs.get("$schema") != gs.get("$schema"):
        h.append("$schema bildirimi")
    h += [f"desteklenmeyen girdi şeması anahtarı {k}" for k in sema_anahtarlari(gs)]
    sablon = copy.deepcopy(NORM["ek_b_cikti_sablonu"])
    sablon["oneOf"][0]["properties"]["result"] = cs["oneOf"][0]["properties"]["result"]
    if "$defs" in cs:
        sablon["$defs"] = cs["$defs"]
    if cs != sablon or cs["oneOf"][0]["properties"]["result"] in ({}, True):
        h.append("çıktı şeması Ek B şablonuna uymuyor")
    dogrulayici = Dogrulayici(cs)
    for sema in (gs, cs):
        try:
            desenleri_denetle(sema)
        except ValueError as e:
            h.append(f"ECMA-262 deseni çevrilemiyor: {e}")
    for sema_adi, sema in (("girdi", gs), ("cikti", cs)):
        for desen in desenler(sema):
            oge = desteklenmeyen_oge(desen)
            if oge:
                h.append(f"{sema_adi} şemasında ECMA eşdeğerliği garanti edilmeyen öge {oge!r}: {desen}")
    vek = json.loads((kok / "tests/vectors.json").read_text("utf-8"))
    kapsam = {"typical": set(m["input_partitions"]), "boundary": set(m["boundaries"]), "edge": set(m["known_edge_cases"])}
    tum_kimlik = set(sum(listeler, []))
    if len({x["id"] for x in vek}) != len(vek):
        h.append("yinelenen vektör kimliği")
    for x in vek:
        if set(x) != {"id", "case", "covers", "input", "expected", "expected_exit", "oracle"}:
            h.append(f"vektör alanları: {x['id']}")
        if not set(x["covers"]) <= tum_kimlik or x["covers"] != sorted(set(x["covers"])):
            h.append(f"covers çözülemiyor: {x['id']}")
        if x["case"] in kapsam and not set(x["covers"]) & kapsam[x["case"]]:
            h.append(f"{x['case']} vektörü kendi listesinden kimlik içermiyor: {x['id']}")
        if list(dogrulayici.iter_errors(x["expected"])):
            h.append(f"beklenen yanıt çıktı şemasına uymuyor: {x['id']}")
        if x["expected_exit"] != (0 if x["expected"]["ok"] else 2):
            h.append(f"expected_exit: {x['id']}")
    for tur, gerekli in kapsam.items():
        eksik = gerekli - {k for x in vek if x["case"] == tur for k in x["covers"]}
        if eksik:
            h.append(f"{tur} kapsamı eksik: {sorted(eksik)}")
    for md in kok.rglob("*.md"):
        for hedef in re.findall(r"\]\(([^)#\s]+)", md.read_text("utf-8")):
            if not hedef.startswith("http") and not (md.parent / hedef).exists():
                h.append(f"asılı bağlantı: {md.name} -> {hedef}")
    return h, n


def sp02(kok):
    h = []
    m = json.loads((kok / "manifest.json").read_text("utf-8"))
    if m["implementation"]["kind"] != "original" or m["source"] is not None:
        h.append("özgün tür/kaynak uyuşmazlığı")
    agac = ast.parse((kok / m["implementation"]["path"]).read_text("utf-8"))
    sembol = m["implementation"]["symbol"]
    tanimli = [d for d in agac.body if isinstance(d, ast.FunctionDef) and d.name == sembol]
    main = [d for d in agac.body if isinstance(d, ast.FunctionDef) and d.name == "main"]
    if len(tanimli) != 1:
        h.append("sembol tanımlı değil veya birden çok")
    if not main or not any(isinstance(c, ast.Call) and getattr(c.func, "id", None) == sembol for c in ast.walk(main[0])):
        h.append("sembol main() içinde çağrılmıyor")
    if sembol not in (kok / "SOURCE.md").read_text("utf-8"):
        h.append("SOURCE.md sembolü kaydetmiyor")
    return h


KISISEL = re.compile(r"/home/|/root/|privaterelay|claude\.ai/code|[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+\.[A-Za-z]{2,}")
IZINLI = {"MIT", "BSD-2-Clause", "BSD-3-Clause", "Apache-2.0", "ISC", "PSF-2.0", "Python-2.0"}


def sp03(kok):
    h = []
    m = json.loads((kok / "manifest.json").read_text("utf-8"))
    for yol, beklenen in m["files_sha256"].items():
        if sha((kok / yol).read_bytes()) != beklenen:
            h.append(f"özet uyuşmazlığı: {yol}")
    bilesen = m["license"]["components"]
    if [c["id"] for c in bilesen] != sorted({c["id"] for c in bilesen}):
        h.append("bileşen kimlikleri sırasız/yinelenmiş")
    for c in bilesen:
        if c["scope"] == "skill" and not set(c["effective_spdx"]) <= IZINLI:
            h.append(f"izin dışı lisans: {c['id']}")
    bag = m["runtime"]["dependencies"]
    if [d["name"] for d in bag] != sorted(d["name"] for d in bag):
        h.append("bağımlılıklar sırasız")
    if any(d["component_id"] not in {c["id"] for c in bilesen} for d in bag):
        h.append("bağımlılık lisans kaydına bağlı değil")
    lisans = (kok / "LICENSE").read_text("utf-8")
    if "MIT License" not in lisans or "Copyright (c) Skillpack contributors" not in lisans:
        h.append("LICENSE MIT tam metni değil")
    if "üçüncü taraf malzeme bulunmaz" not in (kok / "NOTICE").read_text("utf-8"):
        h.append("NOTICE üçüncü taraf durumunu belirtmiyor")
    for p in kok.rglob("*"):
        if p.is_file() and KISISEL.search(p.read_text("utf-8", errors="replace")):
            h.append(f"kişisel veri/yol izi: {p.relative_to(kok)}")
    return h


def on_test(kok, ad, arsiv_sha, py_surum):
    """Geliştirme ön testi (kapı değildir): yalıtımsız, güvenilen yerel kodla."""
    satir = []
    surumler = subprocess.run([str(ORTAM_PY), "-c", "import importlib.metadata as m;print(' '.join(f'{n}={m.version(n)}' for n in ['iniconfig','packaging','pluggy','pytest']))"],
                              capture_output=True, text=True).stdout.strip()
    kilit = " ".join(f"{n}={s}" for n, s, *_ in TEST_KILIDI)
    satir.append(f"test ortamı kilidi: {'EŞLEŞİYOR' if surumler == kilit else 'UYUŞMUYOR ' + surumler}")
    with tempfile.TemporaryDirectory() as tmp:
        kopya = Path(tmp) / ad
        shutil.copytree(kok, kopya)
        r = subprocess.run([str(ORTAM_PY), "-B", "-m", "pytest", "-q", "-p", "no:cacheprovider", "tests/test_contract.py"],
                           cwd=kopya, capture_output=True, text=True, env={"PATH": "/usr/bin:/bin", "PYTHONDONTWRITEBYTECODE": "1"})
        satir.append("pytest: " + r.stdout.strip().splitlines()[-1] if r.stdout.strip() else "pytest: çıktı yok")
        pytest_ok = r.returncode == 0
        if not pytest_ok:
            satir.append(r.stdout[-3000:])
    vek = json.loads((kok / "tests/vectors.json").read_text("utf-8"))
    ilk = next(x for x in vek if x["case"] == "typical")
    ham = json.dumps(ilk["input"], ensure_ascii=False).encode("utf-8")
    dogrudan = subprocess.run([sys.executable, "-B", "tool/main.py"], input=ham, cwd=kok, capture_output=True, env={})
    runner = subprocess.run([str(DOG_PY), str(RUNNER), "run", ad, tanimlar.SURUM, arsiv_sha], input=ham,
                            capture_output=True, env=dict({k: v for k, v in os.environ.items() if k == "SKILL_RUNNER_PYTHON"}, SKILL_RUNNER_MOD="aday"))
    runner_ok = (runner.returncode, runner.stdout) == (dogrudan.returncode, dogrudan.stdout) and "isci: baslatildi" in runner.stderr.decode()
    sema_disi = subprocess.run([str(DOG_PY), str(RUNNER), "run", ad, tanimlar.SURUM, arsiv_sha], input=b'{"tanimsiz_alan":1}',
                               capture_output=True, env=dict({k: v for k, v in os.environ.items() if k == "SKILL_RUNNER_PYTHON"}, SKILL_RUNNER_MOD="aday"))
    sema_ok = (sema_disi.returncode == 2 and json.loads(sema_disi.stdout)["error"]["code"] == "INVALID_INPUT"
               and "isci: baslatilmadi" in sema_disi.stderr.decode())
    satir.append(f"runner geçerli çağrı ({ilk['id']}): {'EŞLEŞTİ' if runner_ok else 'UYUŞMADI'} çıkış={runner.returncode}")
    satir.append(f"runner şema dışı istek: {'INVALID_INPUT, işçi açılmadı' if sema_ok else 'BEKLENEN DEĞİL'}")
    tamam = pytest_ok and runner_ok and sema_ok and "EŞLEŞİYOR" in satir[0]
    return ("PASS" if tamam else "FAIL"), "\n".join(satir) + "\n"


# ======================================================================= katalog
def katalog_yukle():
    yol = KATALOG / "katalog.json"
    return json.loads(yol.read_text("utf-8")) if yol.exists() else {"paketler": []}


def katalog_yaz(k):
    k["paketler"].sort(key=lambda p: (p["name"], p["version"]))
    (KATALOG / "katalog.json").write_bytes(jcs_dosya(k))


def paketi_isle(t, py_surum, ek_dosyalar=None):
    ad, baslangic = t["ad"], simdi()
    kap = Kapilar(ad)
    with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b:
        ziplar = []
        for tmp in (a, b):           # SP08: iki ayrı çalışma dizininde bağımsız üretim
            dosyalar = paket_dosyalari(t, py_surum, ek_dosyalar)
            z = Path(tmp) / f"{ad}-{tanimlar.SURUM}.zip"
            zip_yaz(ad, dosyalar, z)
            ziplar.append(z)
        s1, s2 = sha(ziplar[0].read_bytes()), sha(ziplar[1].read_bytes())
        cikar = Path(a) / "cikar"
        kok = guvenli_cikar(ziplar[0], cikar) / ad
        h1, notlar = sp01(kok, ziplar[0], ad)
        kap.yaz("SP01", "FAIL" if h1 else "PASS", "; ".join(h1) or "Künye, anatomi, ZIP ve Agent Skills denetimleri geçti.",
                "\n".join(h1 + notlar) + "\n")
        h2 = sp02(kok)
        kap.yaz("SP02", "FAIL" if h2 else "PASS", "; ".join(h2) or "Özgün görev ve çalışan sembol statik olarak doğrulandı.",
                "\n".join(h2) + "\nsembol: " + t["sembol"] + "\n")
        h3 = sp03(kok)
        kap.yaz("SP03", "FAIL" if h3 else "PASS", "; ".join(h3) or "Lisans, özet envanteri ve kişisel veri taraması geçti.",
                "\n".join(h3) + "\n")
        kap.yaz("SP08", "PASS" if s1 == s2 else "FAIL", f"İki bağımsız üretimin ZIP özeti {'eşleşti' if s1 == s2 else 'farklı'}.",
                f"uretim-1 {s1}\nuretim-2 {s2}\n")
        kap.yaz("SP09", "BLOCKED", "Usta onayı, Ed25519 yayın imzası ve yayın kaydı yok.")
        statik_fail = any(kap.sonuc[k]["status"] == "FAIL" for k in ("SP01", "SP02", "SP03", "SP08"))
        on, dogruluk = ("FAIL", "Statik kapılardan biri FAIL; kod çalıştırılmadı.\n"), None
        if statik_fail:
            kap.yaz("SP04", "BLOCKED", "Statik kapılardan biri FAIL; aday kod kafese alınmadı.")
            for k in ("SP05", "SP06", "SP07"):
                kap.yaz(k, "BLOCKED", "Statik kapılardan biri FAIL.")
        else:                         # SP01–SP03 geçmeden aday kod çalıştırılmaz (§8)
            KATALOG.mkdir(exist_ok=True)
            (KATALOG / "zip").mkdir(exist_ok=True)
            hedef_zip = KATALOG / "zip" / f"{ad}-{tanimlar.SURUM}.zip"
            shutil.copyfile(ziplar[0], hedef_zip)
            kopya = KATALOG / "kopya" / s1
            if kopya.exists():
                shutil.rmtree(kopya)
            guvenli_cikar(hedef_zip, kopya)
            k = katalog_yukle()
            k["paketler"] = [p for p in k["paketler"] if p["name"] != ad]
            k["paketler"].append({"name": ad, "version": tanimlar.SURUM, "archive_sha256": s1,
                                  "zip": f"zip/{ad}-{tanimlar.SURUM}.zip", "kok": f"kopya/{s1}/{ad}", "karar": "ADAY"})
            katalog_yaz(k)
            olcum = OLCUM
            kap.yaz("SP04", olcum.durum, olcum.neden, jcs(olcum.kayit) + "\n" if olcum.kayit else None)
            if olcum.durum == "PASS":
                d5, n5, k5, dogruluk = yalitim.sp05(olcum, hedef_zip, ad, tanimlar.SURUM, s1, KATALOG / "zip")
                kap.yaz("SP05", d5, n5, k5)
                d6, n6, k6 = yalitim.sp06(olcum, hedef_zip, ad, tanimlar.SURUM, s1, KATALOG / "zip")
                kap.yaz("SP06", d6, n6, k6)
                d7, n7, k7 = yalitim.sp07(olcum, hedef_zip, ad, tanimlar.SURUM, s1, UYUM)
                kap.yaz("SP07", d7, n7, k7 + "\n".join(UYUM["satirlar"]) + "\n")
            else:
                for k_ in ("SP05", "SP06", "SP07"):
                    kap.yaz(k_, "BLOCKED", "Önkoşul SP04 sağlanmadı.")
            on = on_test(kopya / ad, ad, s1, py_surum)
        karar = kap.karar()
        if not statik_fail:           # katalog son kararı taşır; REJECTED kayıt Runner'da reddedilir
            k = katalog_yukle()
            for p in k["paketler"]:
                if p["name"] == ad:
                    p["karar"] = karar
            katalog_yaz(k)
    rapor = {
        "standard_version": STANDART, "name": ad, "version": tanimlar.SURUM, "archive_sha256": s1,
        "decision": karar, "truth_level": dogruluk, "started_at": baslangic, "completed_at": simdi(),
        "environment": {"platform": f"{platform.system().lower()}-{platform.machine()}", "python": py_surum,
                        "producer": f"skillpack-fabrika {URETICI}", "validator": f"skillpack-fabrika-dogrulayici {DOGRULAYICI}",
                        "agentskills_validator": "skills-ref 0.1.1",
                        "runner": "skillchain Runner (chain/skillchain/runner.py, kafes.py) + koordinator/runner/skill_runner.py yetki sarmalayıcısı"},
        "checks": kap.sonuc,
    }
    RAPOR.mkdir(exist_ok=True)
    (RAPOR / f"{ad}-{tanimlar.SURUM}.validation.json").write_bytes(jcs_dosya(rapor))
    (RAPOR / f"{ad}-{tanimlar.SURUM}.on-test.txt").write_text(on[1], "utf-8")
    return {"sha": s1, "karar": karar, "on_test": on[0], "truth_level": json.loads(
        paket_dosyalari(t, py_surum, ek_dosyalar)["manifest.json"])["truth_level"]}


# ======================================================================= arşiv
def arsiv_kur(sonuclar, sozluk):
    satirlar, gorulen, reddedilen = [], {}, []
    for ad, kume, islev, islev_oz, girdi, cikti in tanimlar.ARSIV:
        kimlik = f"{ad}@{tanimlar.SURUM}"
        islev_etiketi = 1
        for o in islev_oz:
            islev_etiketi *= sozluk["ozellikler"][o]
        anahtar = (kume, islev_etiketi)
        if anahtar in gorulen:
            reddedilen.append({"kimlik": kimlik, "kume": kume, "islev": islev,
                               "neden": f"es anlamli islev: ayni kumede {gorulen[anahtar]} var"})
            continue
        if ad not in sonuclar or sonuclar[ad]["karar"] == "REJECTED":
            reddedilen.append({"kimlik": kimlik, "kume": kume, "islev": islev, "neden": "katalogda yok veya REJECTED"})
            continue
        gorulen[anahtar] = kimlik
        s = sonuclar[ad]
        satirlar.append({
            "kimlik": kimlik,
            "girdi": {alan: sozluk_carpim(sozluk, e) for alan, e in girdi.items()},
            "cikti": {alan: sozluk_carpim(sozluk, e) for alan, e in cikti.items()},
            "islev": islev, "islev_etiketi": islev_etiketi, "kume": kume,
            "kanit": {"karar": s["karar"], "on_test": s["on_test"], "truth_level": s["truth_level"]},
            "ozet": s["sha"],
        })
    # çapraz kontrol: etiketlenen alanlar paket şemasındaki gerçek alanlar olmalı
    for r in satirlar:
        ad = r["kimlik"].split("@")[0]
        p = next(p for p in katalog_yukle()["paketler"] if p["name"] == ad)
        kok = KATALOG / p["kok"]
        gs = json.loads((kok / "schema/input.schema.json").read_text("utf-8"))
        cs = json.loads((kok / "schema/output.schema.json").read_text("utf-8"))["oneOf"][0]["properties"]["result"]
        assert set(r["girdi"]) == set(gs["required"]), (ad, "girdi alanları")
        assert set(r["cikti"]) <= set(cs["properties"]), (ad, "çıktı alanları")
    metin = "".join(jcs(r) + "\n" for r in satirlar).encode("utf-8")
    (KOK / "arsiv.jsonl").write_bytes(metin)
    (RAPOR / "arsiv-reddedilen.json").write_bytes(jcs_dosya(reddedilen))
    return metin, reddedilen


def main():
    for yol in (KATALOG, RAPOR):
        if yol.exists():
            shutil.rmtree(yol)
    KATALOG.mkdir()
    RAPOR.mkdir()
    py_surum = ortam_python_surumu()
    global OLCUM, UYUM
    OLCUM = yalitim.Olcum(os.environ.get("SKILL_RUNNER_PYTHON") or sys._base_executable)
    print(f"SP04 ölçümü: {OLCUM.durum} — {OLCUM.neden}")
    UYUM = {"durum": "BLOCKED", "yol": "-", "satirlar": [], "hatali": []}
    if OLCUM.durum == "PASS":
        temiz = [t for t in tanimlar.PAKETLER if t["ad"] in ("liste-say", "metin-ayir")]
        UYUM = yalitim.uyumluluk(OLCUM, temiz, paket_dosyalari, zip_yaz, tanimlar.SURUM, py_surum)
        print(f"§7.4 Runner uyumluluğu: {UYUM['durum']}")
        for satir in UYUM["satirlar"]:
            print("  " + satir)
    sonuclar = {}
    for t in tanimlar.PAKETLER:
        sonuclar[t["ad"]] = paketi_isle(t, py_surum)
        s = sonuclar[t["ad"]]
        print(f"{t['ad']:22} karar={s['karar']:9} on_test={s['on_test']:4} truth={s['truth_level']:9} {s['sha'][:16]}")
    sozluk = json.loads((KOK / "sozluk.json").read_text("utf-8"))
    arsiv, reddedilen = arsiv_kur(sonuclar, sozluk)
    print(f"arsiv.jsonl: {arsiv.count(b'\n')} satır; reddedilen: {[(r['kimlik'], r['kume'], r['neden']) for r in reddedilen]}")
    t = eslestirici.tanim({ad: s["sha"] for ad, s in sonuclar.items()})
    s = paketi_isle(t, py_surum, {"assets/arsiv.jsonl": arsiv, "assets/sozluk.json": jcs_dosya(sozluk)})
    print(f"{t['ad']:22} karar={s['karar']:9} on_test={s['on_test']:4} truth={s['truth_level']:9} {s['sha'][:16]}")


if __name__ == "__main__":
    main()
