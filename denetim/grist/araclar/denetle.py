"""Bağımsız denetçi: SKILLPACK_STANDARDI v3.0.0 §8 kapıları SP01–SP09, paket başına §8.1 raporu.

Fabrikanın hakemini (fabrika/hat.py) kullanmaz, üreticinin raporlarını okumaz. Paketleri değiştirmez.
Kapı durumu yalnız §8 tablosundaki "PASS için gerekli kanıt"a göre verilir; standardın başka bir maddesine
aykırı görünen ama kapı kanıtını bozmayan durumlar `gozlemler` altında ayrıca yazılır.

    <runner-python> denetle.py ortak                 # ortam, yalıtım ve Runner §7.4 kanıtı (bir kez)
    <runner-python> denetle.py paket <zip> [<zip>..] # paket denetimi
"""
import ast
import base64
import hashlib
import io
import json
import os
import re
import shutil
import struct
import subprocess
import sys
import time
import zipfile
from pathlib import Path, PurePosixPath

import jsonschema
import rfc8785

ARAC = Path(__file__).resolve().parent
KOK = Path(os.environ.get("DENETIM_CIKTI", ARAC.parent))
KANIT = KOK / "kanit"
RAPOR = KOK / "raporlar"
A = Path("/opt/sp-audit")
PY = str(A / "py31214/bin/python3.12")
RPY = str(A / "rvenv/bin/python")
TPY = str(A / "tenv/bin/python")
UPY = str(A / "upenv/bin/python")
SREF = str(A / "srefenv/bin/agentskills")
GRIST = Path("/home/user/gristlabs/grist-core")
IS = Path(os.environ.get("DENETIM_IS", "/tmp/denetim-is"))          # geçici çalışma alanı
RUNNER = Path(os.environ["DENETIM_RUNNER"])                         # ortak Runner'ın chain/ dizini (main)
STD = Path(os.environ["DENETIM_STANDART"])                          # standart metni
URETIM = Path(os.environ.get("DENETIM_URETIM", ""))                 # iki bağımsız üretim ağacı (A, B)
URETIM_COMMIT = os.environ.get("DENETIM_URETIM_COMMIT", "")
DENETCI = "bagimsiz-denetci 1.0.0 (denetim/grist/araclar/denetle.py)"
AZAMI_DOSYA, AZAMI_BAYT = 4096, 64 * 1024 * 1024
MSG = {"INPUT_TOO_LARGE": "Girdi boyut sınırını aştı.", "INVALID_JSON": "Girdi geçerli JSON değil.",
       "INVALID_INPUT": "Girdi koşulları karşılanmadı."}
YOL_PARCA = re.compile(r"^[A-Za-z0-9_][A-Za-z0-9._-]*$")
IZINLI = {"MIT", "BSD-2-Clause", "BSD-3-Clause", "Apache-2.0", "ISC", "PSF-2.0", "Python-2.0"}
# Pakete kopyalanan kitaplıkların bağımsız kaynakları: (PyPI tekerleği, kaynak arşivi, git çalışma kopyası, git alt yolu)
TEDARIK = {"fastjsonschema": ("fastjsonschema-2.22.3-py3-none-any.whl", "fastjsonschema-2.22.3.tar.gz", "fjs", "fastjsonschema"),
           "rfc8785": ("rfc8785-0.1.4-py3-none-any.whl", "rfc8785-0.1.4.tar.gz", "rfc", "src/rfc8785")}


def sha(b):
    return hashlib.sha256(b).hexdigest()


def jcs(v):
    return rfc8785.dumps(v)


def kati_json(b):
    if b.startswith(b"\xef\xbb\xbf"):
        raise ValueError("BOM")

    def cift(p):
        d = {}
        for k, v in p:
            if k in d:
                raise ValueError("yinelenen anahtar")
            d[k] = v
        return d

    def sabit(c):
        raise ValueError("sonlu olmayan sayı")
    return json.loads(b.decode("utf-8"), object_pairs_hook=cift, parse_constant=sabit)


class Kapi:
    def __init__(self, kimlik):
        self.kimlik, self.k, self.gozlem, self.ek_veri = kimlik, [], [], {}

    def ek(self, ad, sonuc, ayrinti=""):
        """sonuc: True=PASS, False=FAIL, None=BLOCKED (yapılamadı), "SKIP"=uygulanamaz alt kontrol."""
        self.k.append({"kontrol": ad, "sonuc": {True: "PASS", False: "FAIL", None: "BLOCKED"}.get(sonuc, sonuc),
                       "ayrinti": ayrinti if isinstance(ayrinti, (str, dict, list)) else str(ayrinti)})
        return sonuc

    def dene(self, ad, f):
        try:
            r = f()
            ok, ayr = r if isinstance(r, tuple) else (r, "")
        except Exception as e:  # noqa: BLE001  denetim kodu hata verirse o kontrol geçmiş sayılmaz
            ok, ayr = False, f"{type(e).__name__}: {e}"[:300]
        return self.ek(ad, bool(ok) if ok not in (None, "SKIP") else ok, ayr)

    @property
    def durum(self):
        s = {x["sonuc"] for x in self.k}
        return "FAIL" if "FAIL" in s else "BLOCKED" if "BLOCKED" in s else "PASS"

    def neden(self):
        kotu = [x for x in self.k if x["sonuc"] in ("FAIL", "BLOCKED")]
        if not kotu:
            n = sum(x["sonuc"] == "PASS" for x in self.k)
            atla = sum(x["sonuc"] == "SKIP" for x in self.k)
            return f"{n} alt kontrol geçti" + (f", {atla} uygulanamaz (gerekçeli SKIP)" if atla else "") + \
                (f"; {len(self.gozlem)} gözlem" if self.gozlem else "")
        return "; ".join(f"{x['kontrol']}: {x['ayrinti'] if isinstance(x['ayrinti'], str) else json.dumps(x['ayrinti'], ensure_ascii=False)}"[:400]
                         for x in kotu)[:1800]

    def yaz(self, dizin):
        dizin.mkdir(parents=True, exist_ok=True)
        govde = {"kapi": self.kimlik, "durum": self.durum, "kontroller": self.k, "gozlemler": self.gozlem, **self.ek_veri}
        yol = dizin / f"{self.kimlik}.json"
        yol.write_text(json.dumps(govde, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        return {"path": yol.relative_to(KOK).as_posix(), "sha256": sha(yol.read_bytes())}


def engelli(kimlik, onkosul, neden):
    k = Kapi(kimlik)
    k.ek("onkosul", None, f"önkoşul {onkosul}: {neden}")
    return k


def kafes(isler):
    r = subprocess.run([RPY, "-B", str(ARAC / "kafes_kos.py")], cwd=RUNNER, input=json.dumps(isler).encode(),
                       capture_output=True)
    if r.returncode != 0:
        raise RuntimeError("kafes yardımcısı: " + r.stderr.decode("utf-8", "replace")[-400:])
    out = json.loads(r.stdout)
    for o in out:
        for a in ("stdout", "stderr"):
            if a + "_b64" in o:
                o[a] = base64.b64decode(o.pop(a + "_b64"))
    return out


def b64(b):
    return base64.b64encode(b).decode()


def standart_semasi(baslik):
    metin = STD.read_text(encoding="utf-8")
    bolum = metin[metin.index(baslik):]
    return json.loads(bolum[bolum.index("```json") + 7:bolum.index("```", bolum.index("```json") + 7)])


def git(depo, *a):
    return subprocess.run(["git", "-C", str(depo), *a], capture_output=True, check=True).stdout


# --------------------------------------------------------------------------------------------- SP01
def zip_denetimi(k, veri, ad_beklenen=None):
    zf = zipfile.ZipFile(io.BytesIO(veri))
    infos = zf.infolist()
    adlar = [i.filename for i in infos]
    toplam = sum(i.file_size for i in infos)
    k.ek("arsiv-butcesi", len(infos) <= AZAMI_DOSYA and toplam <= AZAMI_BAYT,
         {"uygulanan_azami_dosya": AZAMI_DOSYA, "uygulanan_azami_toplam_bayt": AZAMI_BAYT, "dosya": len(infos), "toplam_bayt": toplam})
    sorun = []
    eocd = veri.rfind(b"PK\x05\x06")
    if eocd != len(veri) - 22:
        sorun.append("arşiv sonunda yorum ya da ek veri")
    else:
        _, disk, cd_disk, n_disk, n_top, cd_boy, cd_off, yorum = struct.unpack("<4s4H2LH", veri[eocd:eocd + 22])
        if (disk, cd_disk, yorum) != (0, 0, 0) or n_disk != n_top or n_top != len(infos):
            sorun.append("EOCD disk/yorum/sayım")
        if cd_off + cd_boy != eocd or veri[eocd - 20:eocd - 16] == b"PK\x06\x07":
            sorun.append("merkezi dizin sonrası veri ya da ZIP64")
        konum = 0
        for i in sorted(infos, key=lambda x: x.header_offset):
            if i.header_offset != konum:
                sorun.append(f"{i.filename}: ön/ara veri"); break
            imza, ver, bayrak, yontem, zaman, tarih, crc, cs, us, nl, el = struct.unpack("<4s5H3L2H", veri[konum:konum + 30])
            ad = veri[konum + 30:konum + 30 + nl]
            if (imza, ver, bayrak, yontem, zaman, tarih, el) != (b"PK\x03\x04", 20, 0, 0, 0, 0x21, 0):
                sorun.append(f"{i.filename}: yerel başlık alanları")
            if (crc, cs, us, ad) != (i.CRC, i.compress_size, i.file_size, i.filename.encode()):
                sorun.append(f"{i.filename}: yerel/merkezi uyuşmazlık")
            konum += 30 + nl + el + cs
        if konum != cd_off:
            sorun.append("yerel girdilerden sonra ek veri")
    for i in infos:
        mod = i.external_attr >> 16
        if i.is_dir():
            sorun.append(f"{i.filename}: dizin girdisi")
        if (i.compress_type, i.date_time, i.create_system, i.create_version, i.extract_version, i.flag_bits,
                i.internal_attr, mod, i.extra, i.comment, i.volume) != (0, (1980, 1, 1, 0, 0, 0), 3, 20, 20, 0, 0, 0o100644, b"", b"", 0):
            sorun.append(f"{i.filename}: merkezi dizin alanları (yöntem/zaman/sistem/sürüm/bayrak/izin/ek alan)")
    if adlar != sorted(adlar, key=lambda s: s.encode()):
        sorun.append("girdiler ASCII bayt sırasında değil")
    if zf.comment:
        sorun.append("arşiv yorumu")
    for n in adlar:
        if any(p in ("__pycache__", ".git") or p.endswith((".pyc", ".pyo", ".tmp", "~")) for p in n.split("/")):
            sorun.append(f"{n}: yasak içerik")
    k.ek("zip-bicimi-9.1", not sorun, sorun[:8] or f"{len(infos)} girdi: STORED, 1980-01-01, Unix 0100644, sürüm 2.0, ek alan/yorum/ZIP64/ön-son veri yok, sıralı")
    sorun = []
    kokler = {n.split("/")[0] for n in adlar}
    for n in adlar:
        p = n.split("/")
        if not n.isascii() or n.startswith("/") or len(p) < 2 or any(not YOL_PARCA.match(x) or x.endswith(".") for x in p):
            sorun.append(f"{n}: yol kuralı")
    kucuk = [n.lower() for n in adlar]
    if len(set(adlar)) != len(adlar) or len(set(kucuk)) != len(kucuk):
        sorun.append("yinelenen ad ya da büyük/küçük harf çakışması")
    dizinler = {"/".join(n.split("/")[:j]) for n in adlar for j in range(1, len(n.split("/")))}
    if dizinler & set(adlar):
        sorun.append("dosya/dizin çakışması")
    if len(kokler) != 1:
        sorun.append(f"tek üst dizin değil: {sorted(kokler)[:3]}")
    k.ek("guvenli-yollar-2", not sorun, sorun[:8] or "ASCII göreli yollar, tek üst dizin, çakışma/bağlantı/özel dosya yok")
    kok = sorted(kokler)[0]
    return kok, {n[len(kok) + 1:]: zf.read(n) for n in adlar}


def sp01(zyol):
    k = Kapi("SP01")
    veri = zyol.read_bytes()
    c = {"zip": zyol, "veri": veri, "sha": sha(veri)}
    try:
        kok, f = zip_denetimi(k, veri)
    except Exception as e:  # noqa: BLE001
        k.ek("arsiv-okuma", False, f"{type(e).__name__}: {e}")
        return k, c
    c.update(kok=kok, f=f)
    # JSON dosyaları: UTF-8, BOM/çift anahtar yok, JCS + tek LF (§3)
    for rel in ("manifest.json", "schema/input.schema.json", "schema/output.schema.json", "tests/vectors.json"):
        def kontrol(rel=rel):
            v = kati_json(f[rel])
            c[rel] = v
            return jcs(v) + b"\n" == f[rel], "JCS + tek LF" if jcs(v) + b"\n" == f[rel] else "kanonik (JCS+LF) değil"
        k.dene(f"json-kati-jcs:{rel}", kontrol)
    m = c.get("manifest.json")
    if not isinstance(m, dict):
        return k, c
    c["m"] = m
    hatalar = sorted(jsonschema.Draft202012Validator(standart_semasi("## Ek A")).iter_errors(m), key=lambda e: list(e.path))
    k.ek("ek-a-semasi", not hatalar, [f"{'/'.join(map(str, e.path))}: {e.message}"[:200] for e in hatalar[:6]] or "künye Ek A şemasına uyuyor")
    ad, surum = m.get("name"), m.get("version")
    c.update(ad=ad, surum=surum)
    k.ek("arsiv-adi-ve-kok", zyol.name == f"{ad}-{surum}.zip" and kok == ad, f"arşiv {zyol.name}, kök {kok}/, künye {ad}@{surum}")
    zorunlu = ["manifest.json", "SKILL.md", "tool/main.py", "schema/input.schema.json", "schema/output.schema.json",
               "tests/vectors.json", "tests/test_contract.py", "SOURCE.md", "LICENSE", "NOTICE", "TEACHING.md"]
    eksik = [z for z in zorunlu if z not in f]
    ucuncu = [x for x in m["license"]["components"] if x["scope"] == "skill"]
    if ucuncu and not any(n.startswith("licenses/") for n in f):
        eksik.append("licenses/ (üçüncü taraf bileşen var)")
    if m["implementation"]["kind"] != "original" and not any(n.startswith("references/upstream/") for n in f):
        eksik.append("references/upstream/ (kaynaklı tür)")
    k.ek("zorunlu-yollar", not eksik, eksik or "§2 tablosundaki zorunlu ve koşullu yollar mevcut")
    girisler = [n for n in f if n in ("main.py", "scripts/main.py") or (n.startswith("tool/") and n.endswith(".py") and n != "tool/main.py"
                                                                         and b"__main__" in f[n])]
    k.ek("tek-giris-noktasi", "tool/main.py" in f and not girisler and b'__name__ == "__main__"' in f.get("tool/main.py", b""),
         girisler or "tool/main.py tek CLI girişi; kökte/scripts altında main.py yok")
    baska = sorted(n for n in f if not n.startswith("tool/") and n.endswith(".py") and b"__main__" in f[n])
    if baska:
        k.gozlem.append(f"§1 'ikinci çağrı arayüzü' açısından bakılmalı: tool/ dışında doğrudan çalıştırılabilir dosya var: {baska}")
    # çapraz alanlar
    sorun = []
    env = set(m["files_sha256"])
    if env != set(f) - {"manifest.json"}:
        sorun.append(f"files_sha256 kapsamı: eksik {sorted(set(f) - {'manifest.json'} - env)[:3]}, fazla {sorted(env - set(f))[:3]}")
    imp = m["implementation"]
    try:
        tanimlar = [n.name for n in ast.parse(f[imp["path"]]).body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]
    except Exception:  # noqa: BLE001
        tanimlar = None
    if not imp["path"].startswith("tool/") or imp["path"] not in f or tanimlar is None or imp["symbol"] not in tanimlar:
        sorun.append(f"implementation {imp['path']}:{imp['symbol']} tool/ altında tanımlı değil")
    src = m["source"]
    if src:
        kod = [x for x in src["files"] if x["role"] == "code" and x["upstream_path"] == src["entry_path"]]
        if len(kod) != 1:
            sorun.append("entry_path tam bir code kaydıyla eşleşmiyor")
        for alan in ("upstream_path", "package_path"):
            if len({x[alan] for x in src["files"]}) != len(src["files"]):
                sorun.append(f"source.files {alan} benzersiz değil")
        for x in src["files"]:
            yer = "licenses/" if x["role"] in ("license", "notice") else "references/upstream/"
            if x["package_path"] not in f or not x["package_path"].startswith(yer):
                sorun.append(f"{x['package_path']}: yok ya da {yer} altında değil")
            if x["upstream_path"].startswith("/") or ".." in x["upstream_path"].split("/"):
                sorun.append(f"{x['upstream_path']}: göreli değil")
        if [x["package_path"] for x in src["files"]] != sorted(x["package_path"] for x in src["files"]):
            sorun.append("source.files paket yoluna göre sıralı değil")
        if not re.fullmatch(r"https://[A-Za-z0-9.-]+/[A-Za-z0-9._/-]+", src["repository"]):
            sorun.append("repository kanonik HTTPS değil")
    bil = {x["id"]: x for x in m["license"]["components"]}
    if len(bil) != len(m["license"]["components"]) or list(bil) != sorted(bil):
        sorun.append("license.components kimlikleri benzersiz/sıralı değil")
    for x in ucuncu:
        for p in x["paths"] + x["texts"]:
            if p not in f and not any(n.startswith(p + "/") for n in f):
                sorun.append(f"bileşen {x['id']}: {p} pakette yok")
    dep = m["runtime"]["dependencies"]
    adlar = [d["name"] for d in dep]
    if len(set(adlar)) != len(adlar) or adlar != sorted(adlar):
        sorun.append("runtime.dependencies ada göre benzersiz/sıralı değil")
    if "pytest" not in adlar:
        sorun.append("pytest kilit kaydında yok")
    for d in dep:
        if d["component_id"] not in bil:
            sorun.append(f"bağımlılık {d['name']}: component_id çözülmüyor")
        if d["path"] is not None and (not d["path"].startswith("vendor/") or m["files_sha256"].get(d["path"]) != d["sha256"]):
            sorun.append(f"bağımlılık {d['name']}: vendor yolu/özeti")
    listeler = [m["input_partitions"], m["boundaries"], m["known_edge_cases"]]
    hepsi = [x for l in listeler for x in l]
    if len(set(hepsi)) != len(hepsi) or any(l != sorted(l) for l in listeler) or m["bolge"] != sorted(m["bolge"]):
        sorun.append("kapsam kimlikleri ayrık/sıralı değil ya da bolge sırasız")
    k.ek("capraz-alanlar-3", not sorun, sorun[:8] or "envanter kapsamı, uygulama sembolü, kaynak kayıtları, bileşenler, bağımlılıklar, kimlik listeleri tutarlı")
    # şemalar (§5.1, Ek B)
    def semalar():
        s = []
        gi, ci = c["schema/input.schema.json"], c["schema/output.schema.json"]
        taslak = "https://json-schema.org/draft/2020-12/schema"
        for adi, sm in (("girdi", gi), ("çıktı", ci)):
            if sm.get("$schema") != taslak:
                s.append(f"{adi}: $schema")
            jsonschema.Draft202012Validator.check_schema(sm)
            yigin = [sm]
            while yigin:
                v = yigin.pop()
                if isinstance(v, dict):
                    if isinstance(v.get("$ref"), str) and not v["$ref"].startswith("#"):
                        s.append(f"{adi}: dış $ref")
                    yigin.extend(v.values())
                elif isinstance(v, list):
                    yigin.extend(v)
        if gi.get("type") != "object" or gi.get("additionalProperties") is not False:
            s.append("girdi: kapalı nesne değil")
        sablon = standart_semasi("## Ek B")
        dal = ci.get("oneOf", [])
        if ci.get("type") != "object" or len(dal) != 2 or set(ci) - {"$schema", "type", "oneOf", "$defs"}:
            s.append("çıktı: Ek B kök yapısı")
        else:
            if jcs(dal[1]) != jcs(sablon["oneOf"][1]):
                s.append("çıktı: hata dalı Ek B ile aynı değil")
            b = dal[0]
            if (b.get("type"), b.get("additionalProperties"), b.get("required"), b.get("properties", {}).get("ok")) != \
                    ("object", False, ["ok", "result"], {"const": True}) or set(b.get("properties", {})) != {"ok", "result"} \
                    or not b["properties"]["result"]:
                s.append("çıktı: başarı dalı Ek B ile uyuşmuyor ya da result şeması boş")
        return not s, s or "Draft 2020-12, yerel $ref, kapalı girdi nesnesi, çıktı Ek B şablonunda"
    k.dene("semalar-5.1-ekB", semalar)
    # SKILL.md
    def skill():
        s = []
        t = f["SKILL.md"].decode("utf-8")
        mm = re.match(r"---\n(.*?)\n---\n", t, re.S)
        if not mm:
            return False, "ön bilgi sınırları yok"
        satirlar = mm.group(1).split("\n")
        alan = {}
        for l in satirlar:
            a = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", l)
            if not a:
                s.append("ön bilgi düz anahtar: değer satırı değil"); continue
            if a.group(1) in alan:
                s.append(f"yinelenen anahtar {a.group(1)}")
            alan[a.group(1)] = a.group(2)
        if alan.get("name") != ad:
            s.append(f"name {alan.get('name')!r} != {ad!r}")
        d = alan.get("description", "")
        if not (len(d) >= 2 and d[0] == d[-1] and d[0] in "\"'"):
            s.append("description tek satırda tırnaklı değil")
        else:
            uz = len(json.loads(d)) if d[0] == '"' else len(d[1:-1])
            if not 1 <= uz <= 1024:
                s.append("description uzunluğu 1–1024 dışında")
        govde = t[mm.end():]
        c["skill_govde"] = govde
        for sm in ("schema/input.schema.json", "schema/output.schema.json"):
            if f"]({sm})" not in govde:
                s.append(f"{sm} bağlantısı yok")
        ornek = re.findall(r"printf '%s' '(.*)' \| python -B tool/main\.py", govde)
        vek = c.get("tests/vectors.json") or []
        gecerli = [v["id"] for o in ornek for v in vek if _es(o, v["input"]) and v["expected_exit"] == 0]
        gecersiz = [v["id"] for o in ornek for v in vek if _es(o, v["input"]) and v["expected_exit"] == 2]
        c["ornek_gecerli"] = [o for o in ornek for v in vek if _es(o, v["input"]) and v["expected_exit"] == 0][:1]
        if not gecerli:
            s.append("vektörle eşleşen geçerli çağrı örneği yok")
        if not gecersiz:
            s.append("vektörle eşleşen geçersiz çağrı örneği yok")
        if 'echo "$?"' not in govde:
            s.append("çıkış kodunun okunması gösterilmemiş")
        for kim in hepsi:
            if f"`{kim}`" not in govde:
                s.append(f"kapsam kimliği {kim} açıklanmamış")
        for liste in ("boundaries", "known_edge_cases"):
            if not m[liste] and f"`{liste}`" not in govde:
                s.append(f"boş {liste} için gerekçe yok")
        return not s, s or f"ön bilgi geçerli; şema bağlantıları; geçerli örnek = vektör {gecerli[0]}, geçersiz örnek = vektör {gecersiz[0]}; kapsam kimlikleri açıklı"
    k.dene("skill-md-2", skill)
    def baglar():
        kirik = []
        for rel, b in f.items():
            if not rel.endswith(".md") or rel.startswith(("references/upstream/", "licenses/", "vendor/")):
                continue
            t = b.decode("utf-8")
            hedefler = [(h, True) for h in re.findall(r"\]\(([^)#\s]+)", t) if not re.match(r"[a-z]+:", h)]
            hedefler += [(h.rstrip(".,;:)"), False) for h in
                         re.findall(r"(?<![\w/.-])((?:tool|schema|tests|references|licenses|vendor|assets)/[A-Za-z0-9_./-]+)", t)]
            for h, goreli in hedefler:
                aday = PurePosixPath(rel).parent.joinpath(h).as_posix() if goreli else h
                aday = os.path.normpath(aday).rstrip("/")
                if aday not in f and not any(n.startswith(aday + "/") for n in f):
                    kirik.append(f"{rel} -> {h}")
        return not kirik, sorted(set(kirik))[:8] or "belgelerde başvurulan yerel dosyalar arşivde mevcut"
    k.dene("yerel-baglantilar", baglar)
    def teaching():
        t = f["TEACHING.md"].decode("utf-8")
        return f"`{surum}`" in t and "Kural sürümü" in t, f"TEACHING.md kural sürümü {'=' if f'`{surum}`' in t else '!='} paket sürümü {surum}"
    k.dene("teaching-kural-surumu-9.2", teaching)
    # güvenli çıkarma + gerçek kökte Agent Skills doğrulaması
    hedef = IS / "cikarim" / f"{ad}-{surum}"
    if hedef.exists():
        subprocess.run(["chmod", "-R", "u+w", str(hedef)]); shutil.rmtree(hedef)
    for rel, b in f.items():
        p = hedef / ad / rel
        assert (hedef / ad) in p.resolve().parents or p.resolve().parent == (hedef / ad).resolve()
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(b)
        if p.stat().st_size != len(b):
            raise RuntimeError("okunan boyut uyuşmadı")
    subprocess.run(["chmod", "-R", "a+rX,a-w", str(hedef)])
    c["kok_dizin"] = hedef / ad
    r = subprocess.run([SREF, "validate", str(hedef / ad)], capture_output=True, text=True)
    k.ek("agent-skills-dogrulayici", r.returncode == 0, f"skills-ref 0.1.1 validate çıkış {r.returncode}: " +
         (r.stdout + r.stderr).strip().replace(str(hedef), "<çıkarım>")[:200])
    return k, c


def _es(metin, girdi):
    try:
        return jcs(kati_json(metin.encode())) == jcs(girdi)
    except Exception:  # noqa: BLE001
        return False


# --------------------------------------------------------------------------------------------- SP02
_UST = {}


def ust_islevler(commit):
    """Sabit commit'teki sandbox/grist/functions/*.py: üst düzey def kaynak metinleri (bağımsız depodan)."""
    if commit not in _UST:
        tablo, dosyalar = {}, {}
        for yol in git(GRIST, "ls-tree", "-r", "--name-only", commit, "sandbox/grist/functions/").decode().split():
            if not yol.endswith(".py"):
                continue
            metin = git(GRIST, "show", f"{commit}:{yol}").decode("utf-8")
            dosyalar[yol] = metin
            sat = metin.split("\n")
            for n in ast.parse(metin).body:
                if isinstance(n, ast.FunctionDef):
                    bas = min([n.lineno] + [d.lineno for d in n.decorator_list])
                    tablo.setdefault(n.name, []).append((yol, bas, n.end_lineno, "\n".join(sat[bas - 1:n.end_lineno])))
        _UST[commit] = (tablo, dosyalar)
    return _UST[commit]


def sp02(c):
    k = Kapi("SP02")
    m, f = c["m"], c["f"]
    src = m["source"]
    if src is None:
        k.ek("kaynak", None, "original tür: bu denetçi yalnız kaynaklı (grist-core) paketler için köken denetimi kurdu")
        return k
    uzak = git(GRIST, "config", "--get", "remote.origin.url").decode().strip()
    def commit():
        tur = git(GRIST, "cat-file", "-t", src["commit"]).decode().strip()
        return tur == "commit" and uzak == src["repository"], f"{uzak} deposundan bağımsız çekildi; {src['commit']} nesne türü {tur}"
    if not k.dene("commit-bagimsiz-kaynak", commit):
        return k
    def baytlar():
        s = []
        for x in src["files"]:
            ham = git(GRIST, "show", f"{src['commit']}:{x['upstream_path']}")
            if not (sha(ham) == x["sha256"] == sha(f[x["package_path"]])):
                s.append(f"{x['upstream_path']}: depo {sha(ham)[:12]} künye {x['sha256'][:12]} paket {sha(f[x['package_path']])[:12]}")
        return not s, s or f"{len(src['files'])} kaynak dosyası: depo baytı = künye özeti = paket kopyası"
    k.dene("kaynak-dosya-baytlari", baytlar)
    tablo, dosyalar = ust_islevler(src["commit"])
    ana = f["tool/main.py"].decode("utf-8")
    agac = ast.parse(ana)
    sat = ana.split("\n")
    govde = agac.body
    sira = [n.name for n in govde if isinstance(n, ast.FunctionDef)]
    kullanilan = set()
    def baglama():
        s = []
        if "perform" not in sira:
            return False, "perform yok"
        pi = next(i for i, n in enumerate(govde) if isinstance(n, ast.FunctionDef) and n.name == "perform")
        for n in govde[:pi]:
            parca = "\n".join(sat[min([n.lineno] + [d.lineno for d in getattr(n, "decorator_list", [])]) - 1:n.end_lineno])
            if isinstance(n, ast.FunctionDef):
                es = [u for u in tablo.get(n.name, []) if u[3] == parca]
                if not es:
                    s.append(f"{n.name}: kaynaktaki tanımla bayt bayt aynı değil ya da kaynakta yok")
                else:
                    kullanilan.add(es[0][0])
            elif not (isinstance(n, ast.Expr) and isinstance(n.value, ast.Constant)):
                if not any(parca in d.split("\n") or ("\n" + parca + "\n") in d for d in dosyalar.values()):
                    s.append(f"satır {n.lineno}: kaynakta bulunmayan üst düzey deyim")
        hedef = [u for u in tablo.get(src["symbol"], []) if u[0] == src["entry_path"]]
        if not hedef or src["symbol"] not in sira[:sira.index("perform")]:
            s.append(f"{src['symbol']} giriş dosyasında/pakette tanımlı değil")
        p = govde[pi]
        cagri = [x.func.id for x in ast.walk(p) if isinstance(x, ast.Call) and isinstance(x.func, ast.Name)]
        if src["symbol"] not in cagri:
            s.append("perform kaynak sembolünü çağırmıyor")
        mainf = next((n for n in govde if isinstance(n, ast.FunctionDef) and n.name == "main"), None)
        if mainf is None or "perform" not in [x.func.id for x in ast.walk(mainf) if isinstance(x, ast.Call) and isinstance(x.func, ast.Name)]:
            s.append("main perform'u çağırmıyor")
        kopya = [n for n in sira[:sira.index('perform')]]
        return not s, s or f"pakete alınan {kopya} tanımları {src['commit'][:12]} commit'indeki metinle aynı; perform -> {src['symbol']}; main -> perform"
    k.dene("statik-baglama", baglama)
    def dosya_kapsami():
        kayitli = {x["upstream_path"] for x in src["files"] if x["role"] == "code"}
        return kullanilan <= kayitli, f"kod alınan upstream dosyaları {sorted(kullanilan)}; source.files code kayıtları {sorted(kayitli)}"
    k.dene("kaynak-dosya-kapsami-4.2", dosya_kapsami)
    def satirlar():
        t = f["SOURCE.md"].decode("utf-8")
        # "math.py satır 15-24 (`_chain`), 34-37 (`X`)" ve "sembol `SUM` (satır 784-802)" biçimleri
        iddia, dosya = [], src["entry_path"].rsplit("/", 1)[-1]
        for mm in re.finditer(r"(\w+\.py) satır |(\d+)-(\d+) \(`(\w+)`\)|`(\w+)` \(satır (\d+)-(\d+)\)", t):
            if mm.group(1):
                dosya = mm.group(1)
            elif mm.group(2):
                iddia.append((dosya, int(mm.group(2)), int(mm.group(3)), mm.group(4)))
            else:
                iddia.append((src["entry_path"].rsplit("/", 1)[-1], int(mm.group(6)), int(mm.group(7)), mm.group(5)))
        s = []
        for dosya, a, b, adi in iddia:
            # iddia edilen satırlar kaynakta o tanımı kapsamalı ve aynı metin tool/main.py içinde geçmeli
            yol = next((y for y in dosyalar if y.endswith("/" + dosya)), None)
            parca = "\n".join(dosyalar[yol].split("\n")[a - 1:b]) if yol else None
            if adi in tablo:
                kapsar = any(u[0] == yol and a <= u[1] and u[2] == b for u in tablo[adi])
            else:  # işlev değil, modül düzeyi ad: o satırlarda ada atama olmalı
                kapsar = bool(parca) and re.search(rf"^{re.escape(adi)}\s*=", parca, re.M) is not None
            if not (yol and kapsar and parca in ana):
                s.append(f"{dosya} {a}-{b} {adi}")
        if src["commit"] not in t or src["entry_path"] not in t or f"`{src['symbol']}`" not in t or m["implementation"]["symbol"] not in t:
            s.append("SOURCE.md commit/giriş/sembol/çalışan sembol kaydı eksik")
        return not s, s or f"SOURCE.md: commit, giriş, sembol kayıtlı; {len(iddia)} satır aralığı iddiası kaynakla aynı"
    k.dene("source-md-esleme", satirlar)
    def dinamik():
        yasak = [x.func.id for x in ast.walk(agac) if isinstance(x, ast.Call) and isinstance(x.func, ast.Name)
                 and x.func.id in ("eval", "exec", "__import__", "getattr", "globals", "compile")]
        ithal = sorted({a.name.split(".")[0] for x in ast.walk(agac) if isinstance(x, ast.Import) for a in x.names} |
                       {x.module.split(".")[0] for x in ast.walk(agac) if isinstance(x, ast.ImportFrom) and x.module})
        ag = [i for i in ithal if i in ("socket", "http", "urllib", "requests", "subprocess", "socketserver", "asyncio", "ctypes", "importlib")]
        return not yasak and not ag, f"dinamik sembol seçimi {yasak or 'yok'}; ağ/süreç içe aktarımı {ag or 'yok'}; içe aktarılanlar {ithal}"
    k.dene("stub-ikame-yok-statik", dinamik)
    def tek_gorev():
        alan = set(c["schema/input.schema.json"].get("properties", {}))
        return not (alan & {"action", "command", "mode"}), f"girdi alanları {sorted(alan)}"
    k.dene("tek-gorev-3", tek_gorev)
    def kitaplik():
        s, ozet = [], []
        for x in m["license"]["components"]:
            for p in x["paths"]:
                if not p.startswith("vendor/"):
                    continue
                if x["id"] not in TEDARIK:
                    return None, f"{x['id']}: bağımsız kaynak bu denetimde yok"
                teker, _, depo, alt = TEDARIK[x["id"]]
                wz = zipfile.ZipFile(A / "dists" / teker)
                n = 0
                for rel, b in f.items():
                    if rel.startswith(p + "/"):
                        ic = rel[len("vendor/"):]
                        git_yol = A / "git" / depo / alt / rel[len(p) + 1:]
                        w = sha(wz.read(ic)) if ic in wz.namelist() else None
                        g = sha(git_yol.read_bytes()) if git_yol.is_file() else None
                        n += 1
                        if not (w == g == sha(b)):
                            s.append(f"{rel}: paket {sha(b)[:10]} PyPI {str(w)[:10]} git {str(g)[:10]}")
                ozet.append(f"{x['id']}: {n} dosya = PyPI {teker} = git {git(A / 'git' / depo, 'rev-parse', 'HEAD').decode().strip()[:12]}")
        return not s, s[:6] or ozet
    k.dene("kopyalanan-kitapliklar-bagimsiz-kaynak", kitaplik)
    return k


# --------------------------------------------------------------------------------------------- SP03
MIT_GOVDE = ("Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated "
             "documentation files (the \"Software\"), to deal in the Software without restriction")
KISISEL = [("e-posta", r"[\w.+-]+@[\w-]+\.[A-Za-z][\w.-]*"), ("ev/makine yolu", r"(/home/[\w.-]+|/Users/[\w.-]+|/root/|[A-Z]:\\Users)"),
           ("oturum bağlantısı", r"(claude\.ai/code/session|chatgpt\.com/|session_[0-9A-Za-z]{10,})"),
           ("kimlik bilgisi", r"(ghp_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----|"
                              r"(?i:password|passwd|secret|api[_-]?key|token)\s*[=:]\s*['\"][^'\"]{6,})")]


def sp03(c):
    k = Kapi("SP03")
    m, f = c["m"], c["f"]
    def ozetler():
        s = [rel for rel, d in m["files_sha256"].items() if rel not in f or sha(f[rel]) != d]
        return not s and set(m["files_sha256"]) == set(f) - {"manifest.json"}, s[:5] or f"{len(m['files_sha256'])} dosyanın SHA-256 değeri yeniden hesaplandı, hepsi künyeyle aynı"
    k.dene("butun-dosya-ozetleri", ozetler)
    def izin():
        s = [f"{x['id']}: {x['effective_spdx']}" for x in m["license"]["components"] if x["scope"] == "skill" and not set(x["effective_spdx"]) <= IZINLI]
        return not s, s or {x["id"]: x["effective_spdx"] for x in m["license"]["components"] if x["scope"] == "skill"}
    k.dene("izin-listesi-4.4", izin)
    def metinler():
        s, ozet = [], []
        src = m["source"]
        for x in (src["files"] if src else []):
            if x["role"] in ("license", "notice"):
                ham = git(GRIST, "show", f"{src['commit']}:{x['upstream_path']}")
                (ozet if ham == f[x["package_path"]] else s).append(f"{x['package_path']} = depo {x['upstream_path']}")
        for x in m["license"]["components"]:
            if x["scope"] != "skill":
                continue
            if x["id"] in TEDARIK:
                depo = A / "git" / TEDARIK[x["id"]][2]
                for t in x["texts"]:
                    kaynak = depo / t.rsplit("-", 1)[-1]
                    (ozet if kaynak.is_file() and kaynak.read_bytes() == f[t] else s).append(f"{t} = {x['id']} git {kaynak.name}")
            for t in x["texts"]:
                metin = f[t].decode("utf-8", "replace")
                if t.endswith(("LICENSE", "LICENSE.txt")):
                    tani = {"Apache-2.0": "Apache License" in metin and "Version 2.0, January 2004" in metin,
                            "BSD-3-Clause": "Redistribution and use in source and binary forms" in metin and "Neither the name" in metin,
                            "MIT": "Permission is hereby granted, free of charge" in metin}
                    if not all(tani.get(sp, False) for sp in x["effective_spdx"]):
                        s.append(f"{t}: metin {x['effective_spdx']} lisansı olarak tanınmadı")
        return not s, s[:6] or ozet
    k.dene("gercek-lisans-metinleri", metinler)
    def birinci():
        t = " ".join(f["LICENSE"].decode("utf-8").split())
        return t.startswith("MIT License") and MIT_GOVDE in t and "Skillpack contributors" in t and "licenses/" in t, \
            "LICENSE: MIT tam metni, yazar Skillpack contributors, üçüncü taraf lisans yeri (licenses/) gösterilmiş"
    k.dene("birinci-taraf-lisans-4.5", birinci)
    def notice():
        t = f["NOTICE"].decode("utf-8")
        s = []
        for x in m["license"]["components"]:
            if x["scope"] == "skill":
                if x["id"] not in t:
                    s.append(f"{x['id']} NOTICE'ta yok")
                s += [f"{x['id']}: {p} NOTICE'ta bağlanmamış" for p in x["texts"] if p not in t]
        for x in ((m["source"] or {}).get("files") or []):
            # atıf: ham upstream NOTICE dosyası pakette (bayt eşitliği gercek-lisans-metinleri kontrolünde) ve
            # sözcükleri NOTICE içinde geçiyor (noktalama/satır sonu farkı atıf kaybı sayılmaz)
            if x["role"] == "notice" and re.sub(r"\W+", "", f[x["package_path"]].decode()) not in re.sub(r"\W+", "", t):
                s.append("upstream NOTICE atfı NOTICE içinde korunmamış")
        if "değiştirilmeden" not in t and "değiştirilmedi" not in t and "değişiklik" not in t.lower():
            s.append("değişiklik kaydı yok")
        return not s, s or "NOTICE: her bileşen, hak sahibi, lisans dosyası ve değişiklik durumu bağlı; upstream NOTICE atfı korunmuş"
    k.dene("notice-atif-ve-degisiklik", notice)
    def apache_bildirim():
        bas = "\n".join(f["tool/main.py"].decode("utf-8").split("\n")[:4])
        src = m["source"]
        gerek = any("Apache-2.0" in x["effective_spdx"] and "tool/main.py" in x["paths"] for x in m["license"]["components"])
        if not gerek:
            return "SKIP", "tool/main.py Apache-2.0 bileşeni içermiyor"
        return src["commit"] in bas and "Apache-2.0" in bas, "tool/main.py başında köken/değişiklik bildirimi (commit, Apache-2.0, hangi kısmın pakete ait olduğu)"
    k.dene("apache-degisiklik-bildirimi-4.5", apache_bildirim)
    def kilit():
        s = []
        for d in m["runtime"]["dependencies"]:
            yol = A / "wheels" / d["distribution"]
            if not yol.is_file():
                return None, f"{d['distribution']} PyPI'den alınamadı; özet doğrulanamadı"
            if sha(yol.read_bytes()) != d["sha256"] or f"-{d['version']}-" not in d["distribution"]:
                s.append(f"{d['name']}: PyPI dağıtım özeti künyeyle uyuşmuyor")
        ortak = json.loads((KANIT / "ortak/ortam.json").read_text())
        kurulu = ortak["test_ortami_paketleri"]
        for d in m["runtime"]["dependencies"]:
            if kurulu.get(d["name"].lower()) != d["version"]:
                s.append(f"{d['name']}: çevrimdışı kurulan sürüm {kurulu.get(d['name'].lower())}")
        if not ortak["pip_check_temiz"]:
            s.append("pip check: geçişli bağımlılık eksik")
        return not s, s or f"{len(m['runtime']['dependencies'])} bağımlılık: sürüm + PyPI dağıtım SHA-256 doğrulandı; yalnız bu dağıtımlarla çevrimdışı kurulum ve pip check temiz (geçişli kilit tam)"
    k.dene("bagimlilik-kilidi", kilit)
    def tarama():
        birinci_s, ucuncu_s, ornek = [], {}, {}
        ust_metin = "\n".join(b.decode("utf-8", "replace") for rel, b in f.items() if rel.startswith("references/upstream/"))
        for rel, b in sorted(f.items()):
            t = b.decode("utf-8", "replace")
            for ad, desen in KISISEL:
                bul = [x.group(0) for x in re.finditer(desen, t)]
                if bul:
                    if rel.startswith(("references/upstream/", "licenses/", "vendor/")):
                        ucuncu_s[ad] = ucuncu_s.get(ad, 0) + len(bul)
                    else:
                        # kaynak kanıtındaki (references/upstream/) örnek sabitiyle harfi harfine aynı olan eşleşme
                        # upstream test verisidir, üreticiye ait kişisel veri değildir
                        yeni = sorted({b for b in bul if b not in ust_metin})
                        ornek[ad] = ornek.get(ad, 0) + len(bul) - len([b for b in bul if b in yeni])
                        if yeni:
                            birinci_s.append(f"{rel}: {ad} x{len(yeni)}")
        if ucuncu_s:
            k.gozlem.append(f"Değiştirilmemiş üçüncü taraf dosyalarında (upstream kanıtı, lisans/AUTHORS, vendor) desen eşleşmeleri: {ucuncu_s}; hak sahibi atıfları ve kaynak içi metinler, elle bakıldı")
        if ornek:
            k.gozlem.append(f"Birinci taraf dosyalarda (belge, vektör, tool/main.py) desen eşleşmeleri var ama hepsi kaynak kanıtındaki örnek sabitleriyle harfi harfine aynı: {ornek}; upstream test verisi sayıldı")
        return not birinci_s, birinci_s[:6] or f"{len(f)} dosya tarandı: e-posta, ev/makine yolu, oturum bağlantısı, kimlik bilgisi deseni birinci taraf dosyalarda yok"
    k.dene("kisisel-veri-kimlik-taramasi", tarama)
    al = re.findall(r"\(usta, [^)]*\)", f["tool/main.py"].decode("utf-8"))
    if al:
        k.gozlem.append(f"tool/main.py içinde tarihli kişi talimatı alıntısı var: {al[0][:90]} — §4.5 'kullanıcı verisi' ve §9.1 'zaman damgası paket içeriğine alınamaz' açısından karar ustaya ait; kapı kanıtını bozmuyor (metin sabit, yeniden üretim aynı)")
    return k


# --------------------------------------------------------------------------------------------- SP04
def sp04(c):
    k = Kapi("SP04")
    m = c["m"]
    ortak = json.loads((KANIT / "ortak/ortam.json").read_text())
    yal = json.loads((KANIT / "ortak/yalitim.json").read_text())
    k.ek("python-kesin-surum", ortak["python_surum"] == m["runtime"]["python"], f"künye {m['runtime']['python']}, işçi yorumlayıcısı {ortak['python_surum']} (python.org kaynak arşivinden derlendi)")
    k.ek("platform", ortak["platform_kimligi"] == m["runtime"]["platform"], f"künye {m['runtime']['platform']}, makine {ortak['platform_kimligi']}")
    kilit = {d["distribution"]: d["sha256"] for d in m["runtime"]["dependencies"]}
    k.ek("cevrimdisi-kurulum", kilit == ortak["tekerlekler"] and ortak["pip_check_temiz"],
         f"kilitteki {len(kilit)} dağıtım özetleri doğrulanmış yerel depodan --no-index ile kuruldu" if kilit == ortak["tekerlekler"] else "paketin kilidi hazırlanan çevrimdışı depoyla aynı değil")
    k.ek("temiz-cikarim", c["kok_dizin"].is_dir(), "ZIP temiz bir yola çıkarıldı, salt okunur yapıldı")
    k.ek("yalitim-olcumu", yal["durum"] == "PASS", f"aday kodu yüklenmeden: Runner yalıtım ölçümü {yal['olcum_sayisi']} denetim + denetçi kontrol programları ({yal['ozet']})")
    k.ek("sinirlar-ayni", m["limits"] == yal["limits"], "kontrol programları bu paketin künye sınırlarıyla koştu" if m["limits"] == yal["limits"] else f"paket sınırları {m['limits']} kontrol koşusundakinden farklı")
    k.ek_veri["ortak_kanit"] = ["kanit/ortak/ortam.json", "kanit/ortak/yalitim.json"]
    return k


# --------------------------------------------------------------------------------------------- SP05–SP07
IZ = ("import sys, runpy, json\ng=[]\nkod=None\n"
      "def p(fr, ev, arg):\n    if ev=='call' and fr.f_code.co_filename.endswith('tool/main.py') and fr.f_code.co_name not in g: g.append(fr.f_code.co_name)\n"
      "sys.setprofile(p)\nsys.argv=['tool/main.py']\n"
      "try:\n    runpy.run_path('tool/main.py', run_name='__main__')\nexcept SystemExit as e:\n    kod=e.code\n"
      "sys.setprofile(None)\nsys.stderr.write('IZ '+json.dumps({'cagrilan':g,'kod':kod})+'\\n')\nsys.exit(kod)\n")


def hata_govdesi(kod):
    return jcs({"ok": False, "error": {"code": kod, "message": MSG[kod]}}) + b"\n"


def kosular(c):
    """Aday kodun bütün doğrudan koşuları: Runner'ın kafesinde (ağsız, salt okunur, yetkisiz kullanıcı), ayrı süreçlerde."""
    m, vek = c["m"], c["tests/vectors.json"]
    kok = str(c["kok_dizin"])
    lim = m["limits"]
    def is_(etiket, ham, **kw):
        return etiket, dict({"tur": "kafes", "root": kok, "python": PY, "args": ["-B", "tool/main.py"], "limits": lim, "stdin_b64": b64(ham)}, **kw)
    isler = []
    for v in vek:
        for tekrar in (1, 2):
            isler.append(is_(f"v:{v['id']}:{tekrar}", jcs(v["input"])))
    basari = max((v for v in vek if v["expected_exit"] == 0), key=lambda v: len(v["input"]), default=None)  # en çok alanlı başarı girdisi
    c["basari"] = basari
    gecerli = jcs(basari["input"]) if basari else b"{}"
    ilk = next(iter(basari["input"]), "x") if basari else "x"
    cift = ("{" + ",".join(f"{json.dumps(a)}:{jcs(b).decode()}" for a, b in list(basari["input"].items()) + list(basari["input"].items())[:1]) + "}").encode() if basari and basari["input"] else None
    hatalar = [("bos-girdi", b"", "INVALID_JSON"), ("bozuk-json", b'{"a":', "INVALID_JSON"), ("bozuk-utf8", b'{"a":"\xff"}', "INVALID_JSON"),
               ("bom", b"\xef\xbb\xbf" + gecerli, "INVALID_JSON"), ("kok-dizi", b"[]", "INVALID_INPUT"), ("kok-sayi", b"1", "INVALID_INPUT"),
               ("kok-null", b"null", "INVALID_INPUT"), ("birden-cok-belge", gecerli + b" " + gecerli, "INVALID_JSON"),
               ("65537-bayt", gecerli + b" " * (65537 - len(gecerli)), "INPUT_TOO_LARGE"), ("oncelik-buyuk-ve-bozuk", b"x" * 65537, "INPUT_TOO_LARGE"),
               ("sonlu-olmayan-sayi", ("{" + json.dumps(ilk) + ":1e400}").encode(), "INVALID_JSON"),
               ("aralik-disi-tamsayi", ("{" + json.dumps(ilk) + ":9007199254740993}").encode(), "INVALID_JSON")]
    if cift:
        hatalar.append(("cift-anahtar", cift, "INVALID_JSON"))
    gi = c["schema/input.schema.json"]
    dog = jsonschema.Draft202012Validator(gi)
    if basari:
        if gi.get("required"):
            eksik = {a: b for a, b in basari["input"].items() if a != gi["required"][0]}
            hatalar.append(("zorunlu-alan-eksik", jcs(eksik), "INVALID_INPUT"))
        hatalar.append(("fazla-alan", jcs(dict(basari["input"], denetci_fazla_alan=1)), "INVALID_INPUT"))
        yanlis = dict(basari["input"], **{ilk: {"denetci": 1}})
        if not dog.is_valid(yanlis):
            hatalar.append(("yanlis-tip", jcs(yanlis), "INVALID_INPUT"))
    c["hatalar"] = hatalar
    for ad, ham, _ in hatalar:
        isler.append(is_(f"e:{ad}", ham))
    if basari:
        isler.append(is_("d:65536-bayt", gecerli + b" " * (65536 - len(gecerli))))
        ters = json.dumps(dict(reversed(list(basari["input"].items()))), indent=2, ensure_ascii=False).encode()
        isler.append(is_("d:anahtar-sirasi-ve-bosluk", ters))
        isler.append(is_("d:calisma-yolu", gecerli, ic_kok="/baska-yol/kopya"))
        isler.append(is_("d:saat-dilimi-yerel-ayar", gecerli, env={"TZ": "Asia/Tokyo", "LANG": "tr_TR.UTF-8", "LC_ALL": "tr_TR.UTF-8"}))
        isler.append(is_("d:hash-tohumu-1", gecerli, env={"PYTHONHASHSEED": "1"}))
        isler.append(is_("d:hash-tohumu-987654", gecerli, env={"PYTHONHASHSEED": "987654"}))
        isler.append(is_("iz", gecerli, args=["-B", "-c", IZ]))
        for i, o in enumerate(c.get("ornek_gecerli", [])):
            isler.append(is_(f"ornek:{i}", o.encode()))
        # şema geçerli, işlevin kabul etmediği girdi (yalnız gözlem)
        metinli = dict(basari["input"], **{ilk: "denetci-metin"})
        if dog.is_valid(metinli):
            isler.append(is_("g:sema-gecerli-metin", jcs(metinli)))
    isler.append(("pytest", {"tur": "kafes", "root": kok, "python": TPY, "timeout": 300,
                             "args": ["-B", "-m", "pytest", "-q", "-p", "no:cacheprovider", "-rA", "tests"],
                             "limits": dict(lim, processes=16, cpu_ms=10000), "stdin_b64": ""}))
    sonuc = kafes([j for _, j in isler])
    return {e: s for (e, _), s in zip(isler, sonuc)}


def sp05(c, r):
    k = Kapi("SP05")
    m, f, vek = c["m"], c["f"], c["tests/vectors.json"]
    cikti_dog = jsonschema.Draft202012Validator(c["schema/output.schema.json"])
    girdi_dog = jsonschema.Draft202012Validator(c["schema/input.schema.json"])
    def bicim():
        s = []
        if not isinstance(vek, list) or not vek:
            return False, "boş ya da dizi değil"
        if len({v.get("id") for v in vek}) != len(vek):
            s.append("id benzersiz değil")
        kume = {"typical": set(m["input_partitions"]), "boundary": set(m["boundaries"]), "edge": set(m["known_edge_cases"])}
        hepsi = set().union(*kume.values())
        for v in vek:
            i = v.get("id")
            if set(v) != {"id", "case", "covers", "input", "expected", "expected_exit", "oracle"}:
                s.append(f"{i}: alan kümesi"); continue
            if v["case"] not in ("typical", "boundary", "invalid", "edge") or not isinstance(v["input"], dict):
                s.append(f"{i}: case/input")
            if v["covers"] != sorted(set(v["covers"])) or not set(v["covers"]) <= hepsi or (v["case"] in kume and not set(v["covers"]) & kume[v["case"]]):
                s.append(f"{i}: covers")
            if not cikti_dog.is_valid(v["expected"]):
                s.append(f"{i}: expected çıktı şemasına uymuyor")
            ok = v["expected"].get("ok")
            if (v["expected_exit"], ok) not in ((0, True), (2, False)) or (ok is False and v["expected"]["error"]["code"] not in ("INVALID_INPUT", "INPUT_TOO_LARGE")):
                s.append(f"{i}: expected_exit/expected uyumu")
            if ok is False and v["expected"]["error"]["message"] != MSG[v["expected"]["error"]["code"]]:
                s.append(f"{i}: sabit hata metni")
            if v["case"] != "invalid" and not girdi_dog.is_valid(v["input"]):
                s.append(f"{i}: başarı vektörünün girdisi girdi şemasına uymuyor")
            o = v["oracle"]
            if set(o) != {"kind", "reference", "sha256"} or o["kind"] not in ("upstream", "independent", "contract") or not str(o["reference"]).strip():
                s.append(f"{i}: oracle alanları"); continue
            if o["sha256"] is None:
                if o["kind"] != "contract":
                    s.append(f"{i}: sha256 null yalnız contract için")
            else:
                dosya = [rel for rel, b in f.items() if sha(b) == o["sha256"]]
                if not dosya or not any(d in o["reference"] for d in dosya):
                    s.append(f"{i}: oracle özeti paketteki bir kanıt dosyasına çözülmüyor")
        return not s, s[:8] or f"{len(vek)} vektör §7.1 alan/tip kurallarına uyuyor; oracle özetleri yeniden hesaplanıp paket dosyalarına çözüldü"
    k.dene("vektor-bicimi-7.1", bicim)
    def kapsam():
        s = []
        for tur, liste in (("typical", m["input_partitions"]), ("boundary", m["boundaries"]), ("edge", m["known_edge_cases"])):
            for kim in liste:
                if not any(v["case"] == tur and kim in v["covers"] for v in vek):
                    s.append(f"{kim}: {tur} vektörü yok")
        return not s, s or f"girdi sınıfı {len(m['input_partitions'])}, sınır {len(m['boundaries'])}, uç durum {len(m['known_edge_cases'])}: her kimliğin vektörü var"
    k.dene("asgari-kapsam-7.2.1", kapsam)
    # adayın pytest dosyası
    p = r["pytest"]
    cik = p.get("stdout", b"").decode("utf-8", "replace")
    gecen = re.search(r"(\d+) passed", cik)
    kotu = re.findall(r"(\d+) (failed|error|errors|skipped|xfailed|xpassed|deselected)", cik)
    tamam = p.get("exit") == 0 and gecen and int(gecen.group(1)) == len(vek) and not kotu
    k.ek("aday-pytest", bool(tamam), f"kafeste pytest 8.4.2, çıkış {p.get('exit')}: {cik.strip().splitlines()[-1][:120] if cik.strip() else p.get('hata', p.get('stderr', b'')[-200:])}; beklenen toplanan test {len(vek)}")
    # denetçinin kendi CLI koşusu
    tablo, s = [], []
    for v in vek:
        x = r[f"v:{v['id']}:1"]
        bek = jcs(v["expected"]) + b"\n"
        ok = x.get("exit") == v["expected_exit"] and x.get("stdout") == bek
        tablo.append({"vektor": v["id"], "case": v["case"], "beklenen_cikis": v["expected_exit"], "gercek_cikis": x.get("exit"),
                      "beklenen_yanit_sha256": sha(bek), "gercek_yanit_sha256": sha(x.get("stdout", b"")), "tekrar": 2, "sonuc": "PASS" if ok else "FAIL"})
        if not ok:
            s.append(f"{v['id']}: çıkış {x.get('exit')} yanıt {x.get('stdout', b'')[:120]!r}")
    k.ek_veri["vektor_kosulari"] = tablo
    k.ek("vektorler-gercek-cli", not s, s[:6] or f"{len(vek)} vektör: stdout baytları = JCS(expected)+LF ve çıkış kodu aynı (komut: python -B tool/main.py, Python 3.12.14, Runner kafesi)")
    tablo, s = [], []
    for ad, ham, kod in c["hatalar"]:
        x = r[f"e:{ad}"]
        ok = x.get("exit") == 2 and x.get("stdout") == hata_govdesi(kod)
        tablo.append({"test": ad, "girdi_bayt": len(ham), "beklenen": f"{kod}/2", "gercek_cikis": x.get("exit"),
                      "gercek_yanit": x.get("stdout", b"")[:160].decode("utf-8", "replace"), "sonuc": "PASS" if ok else "FAIL"})
        if not ok:
            s.append(f"{ad}: beklenen {kod}/2, gerçek çıkış {x.get('exit')} yanıt {x.get('stdout', b'')[:100]!r}")
    if c["basari"]:
        x = r["d:65536-bayt"]
        ok = x.get("exit") == 0 and x.get("stdout") == jcs(c["basari"]["expected"]) + b"\n"
        tablo.append({"test": "65536-bayt (geçerli girdi + boşluk)", "girdi_bayt": 65536, "beklenen": "başarı/0", "gercek_cikis": x.get("exit"), "sonuc": "PASS" if ok else "FAIL"})
        if not ok:
            s.append(f"65536-bayt: çıkış {x.get('exit')}")
    k.ek_veri["hata_testleri"] = tablo
    yapilmayan = [t for t in ("zorunlu-alan-eksik", "fazla-alan", "yanlis-tip") if t not in [h[0] for h in c["hatalar"]]]
    k.ek("hata-testleri-7.2.2", not s, s[:8] or f"{len(tablo)} JSON çağrı/hata testi geçti" + (f"; uygulanamayan: {yapilmayan} (şema bu durumu reddetmiyor)" if yapilmayan else ""))
    stderrli = sorted(e for e, x in r.items() if e != "pytest" and e != "iz" and x.get("stderr"))
    if stderrli:
        k.gozlem.append(f"stderr'e yazı çıkan koşular: {stderrli[:6]} (§5.2: tanılama kullanıcı argümanı içermemeli; içerik elle bakılmalı)")
    # yürütülen sembol
    def iz():
        x = r["iz"]
        satir = [l for l in x.get("stderr", b"").decode("utf-8", "replace").splitlines() if l.startswith("IZ ")]
        if not satir:
            return False, f"iz alınamadı: çıkış {x.get('exit')}"
        g = json.loads(satir[-1][3:])
        k.ek_veri["yurutulen_semboller"] = g
        gerek = [m["implementation"]["symbol"]] + ([m["source"]["symbol"]] if m["source"] else [])
        ayni = x.get("stdout") == jcs(c["basari"]["expected"]) + b"\n"
        return all(a in g["cagrilan"] for a in gerek) and ayni, f"vektör {c['basari']['id']} koşusunda tool/main.py içinde çağrılanlar {g['cagrilan']}; gereken {gerek}; yanıt beklenenle aynı"
    k.dene("yurutulen-sembol-kaniti", iz) if c["basari"] else k.ek("yurutulen-sembol-kaniti", False, "başarı vektörü yok")
    # gerçek upstream referans koşusu
    def upstream():
        src = m["source"]
        if not src:
            return "SKIP", "original tür"
        secili = [v for v in vek if v["case"] in ("typical", "boundary", "edge")]
        modul = src["entry_path"].replace("sandbox/grist/", "", 1)
        agac = A / "upstream" / src["commit"]          # yetkisiz kullanıcının okuyabildiği yer
        if not agac.is_dir():
            agac.mkdir(parents=True)
            subprocess.run(f"git -C {GRIST} archive {src['commit']} sandbox/grist | tar -x -C {agac}", shell=True, check=True)
        isci = A / "arac" / "upstream_isci.py"
        isci.parent.mkdir(exist_ok=True)
        shutil.copyfile(ARAC / "upstream_isci.py", isci)
        # ağsız ve yetkisiz (uid/gid 65534) ayrı süreç; paket kodu bu süreçte yok
        p_ = subprocess.run(["unshare", "-n", "--", "setpriv", "--reuid=65534", "--regid=65534", "--clear-groups", "--",
                             UPY, "-I", "-B", str(isci), str(agac / "sandbox/grist"), modul, src["symbol"]],
                            input=json.dumps([v["input"] for v in secili]).encode(), capture_output=True, timeout=120,
                            env={"PATH": "/usr/bin:/bin", "HOME": "/nonexistent", "LANG": "C.UTF-8"}, cwd="/")
        if p_.returncode != 0:
            return None, "upstream işçisi çalışmadı: " + p_.stderr.decode("utf-8", "replace")[-200:]
        out = json.loads(p_.stdout)
        s, tab = [], []
        for v, o in zip(secili, out):
            gercek = jcs({"value": o["deger"]}) if o["ok"] else None
            bek = jcs(v["expected"].get("result"))
            paket = r[f"v:{v['id']}:1"].get("stdout", b"")
            ok = gercek == bek and paket == jcs({"ok": True, "result": {"value": o.get("deger")}}) + b"\n"
            tab.append({"vektor": v["id"], "upstream": (gercek or o.get("hata", "")).decode() if isinstance(gercek, bytes) else o.get("hata"),
                        "beklenen_result": bek.decode(), "sonuc": "PASS" if ok else "FAIL"})
            if not ok:
                s.append(f"{v['id']}: upstream {gercek or o.get('hata')!r}, beklenen {bek!r}")
        k.ek_veri["upstream_kiyasi"] = tab
        return not s, s[:6] or f"{len(secili)} tipik/sınır/uç vektör: {src['commit'][:12]} commit'indeki gerçek {src['symbol']} ağsız ve yetkisiz (uid 65534) ayrı süreçte çağrıldı; JCS baytları hem beklenenle hem paket yanıtıyla aynı"
    k.dene("upstream-referans-kosusu-7.2.3", upstream)
    def duzey():
        tur = {v["oracle"]["kind"] for v in vek if v["expected_exit"] == 0}
        bag = [v for v in vek if v["oracle"]["kind"] == "independent"]
        if not bag:
            hesap = "sozlesme"
        else:
            tam = all(any(kim in v["covers"] for v in bag) for kim in m["input_partitions"] + m["boundaries"] + m["known_edge_cases"])
            hesap = "bagimsiz" if tam else "kismi"
        c["duzey"] = hesap
        return hesap == m["truth_level"], f"hesaplanan {hesap} (başarı vektörlerinin oracle türleri {sorted(tur)}, bağımsız vektör {len(bag)}); künye {m['truth_level']}"
    k.dene("truth-level-7.3", duzey)
    def ornek():
        if not c.get("ornek_gecerli"):
            return False, "çalıştırılacak geçerli örnek yok"
        x = r["ornek:0"]
        v = next(v for v in vek if _es(c["ornek_gecerli"][0], v["input"]) and v["expected_exit"] == 0)
        return x.get("exit") == 0 and x.get("stdout") == jcs(v["expected"]) + b"\n", f"SKILL.md'deki geçerli örnek stdin'e verildi: çıkış {x.get('exit')}, yanıt vektör {v['id']} ile aynı"
    k.dene("kullanim-ornegi-7.2.6", ornek)
    if "g:sema-gecerli-metin" in r:
        x = r["g:sema-gecerli-metin"]
        try:
            kod = json.loads(x.get("stdout", b"{}")).get("error", {}).get("code", "başarı")
        except ValueError:
            kod = "çözülemedi"
        if kod == "INTERNAL_ERROR":
            k.gozlem.append("Girdi şeması ilk alanda metni kabul ediyor; işlev bu girdide INTERNAL_ERROR (çıkış 3) veriyor. SKILL.md bunu belgeliyor (ValueError dışı hata → INTERNAL_ERROR), "
                            "ama §5.1 'tür ve aralık kuralları şemada ifade edilir' ve §5.2 INTERNAL_ERROR = 'beklenmedik sonlanma' ile birlikte okunmalı: işlevin kabul etmediği tür şemada daraltılmamış.")
    orc = f.get("references/upstream-oracle.py", b"").decode("utf-8", "replace")
    if "doctest" in orc:
      k.gozlem.append("§7.1: `upstream` vektörünün 'özgün commit'teki sembolün ayrı işçi süreçte doğrudan çağrısından' elde edilmesi ve SOURCE.md'nin yeniden çalıştırma komutunu vermesi istenir. "
                    "Paketin references/upstream-oracle.py dosyası sembolü çağırmıyor; beklenenleri kaynak dosyadaki açıklama (docstring) örneklerinden okuyor. "
                    + ("SOURCE.md yeniden çalıştırma komutu veriyor. " if "python " in f["SOURCE.md"].decode("utf-8") else "SOURCE.md yeniden çalıştırma komutu vermiyor. ") +
                    "Denetçi gerçek sembolü kendisi çağırdı (yukarıdaki upstream kıyası); kapı kanıtı buna dayanır.")
    if not any(v["case"] == "invalid" and girdi_dog.is_valid(v["input"]) for v in vek):
        k.gozlem.append("Pakette şemaya uyan ama işlevin reddettiği (ValueError → INVALID_INPUT) bir geçersiz vektör yok; belgelenen bu yol vektörle sınanmıyor.")
    return k


def sp06(c, r):
    k = Kapi("SP06")
    vek = c["tests/vectors.json"]
    s = [v["id"] for v in vek if r[f"v:{v['id']}:1"].get("stdout") != r[f"v:{v['id']}:2"].get("stdout") or r[f"v:{v['id']}:1"].get("exit") != r[f"v:{v['id']}:2"].get("exit")]
    tip = sum(v["case"] == "typical" for v in vek)
    gec = sum(v["case"] == "invalid" for v in vek)
    k.ek("iki-temiz-surec", not s and tip >= 1 and gec >= 1, s or f"{tip} tipik + {gec} geçersiz + diğer vektörlerin hepsi iki ayrı temiz süreçte: stdout baytları ve çıkış kodu aynı")
    if not c["basari"]:
        k.ek("ortam-varyasyonlari", False, "başarı vektörü yok")
        return k
    taban = r[f"v:{c['basari']['id']}:1"]
    tablo, s = [], []
    for e in ("d:anahtar-sirasi-ve-bosluk", "d:calisma-yolu", "d:saat-dilimi-yerel-ayar", "d:hash-tohumu-1", "d:hash-tohumu-987654"):
        x = r[e]
        ok = x.get("stdout") == taban.get("stdout") and x.get("exit") == 0
        tablo.append({"varyasyon": e[2:], "yanit_sha256": sha(x.get("stdout", b"")), "taban_sha256": sha(taban.get("stdout", b"")), "sonuc": "PASS" if ok else "FAIL"})
        if not ok:
            s.append(f"{e[2:]}: çıkış {x.get('exit')} {x.get('hata', '')}")
    k.ek_veri["varyasyonlar"] = tablo
    k.ek("ortam-varyasyonlari", not s, s or f"vektör {c['basari']['id']}: anahtar sırası/boşluk, farklı çalışma yolu, TZ=Asia/Tokyo + tr_TR yerel ayarı, PYTHONHASHSEED 1 ve 987654 ile kanonik yanıt baytları aynı")
    if len(c["basari"]["input"]) < 2:
        k.gozlem.append("Seçilen başarı girdisinde tek anahtar var; anahtar sırası varyasyonu yalnız boşluk/biçim farkını sınadı.")
    return k


def runner_cli(ad, surum, ozet, ham, python=PY):
    p = subprocess.run([RPY, "-B", "-m", "skillchain.runner", "run", ad, surum, ozet], cwd=RUNNER, input=ham, capture_output=True,
                       env={"PATH": "/usr/bin:/bin", "SKILLCHAIN_WORKER_PYTHON": python, "LANG": "C.UTF-8"}, timeout=120)
    return p.returncode, p.stdout


def sp07(c, r):
    k = Kapi("SP07")
    m, vek = c["m"], c["tests/vectors.json"]
    ad, surum, ozet = c["ad"], c["surum"], c["sha"]
    kat = RUNNER / "catalog" / c["zip"].name
    if not kat.is_file() or sha(kat.read_bytes()) != ozet:
        k.ek("aday-kaydi", None, "paket Runner aday kataloğunda değil")
        return k
    girdi_dog = jsonschema.Draft202012Validator(c["schema/input.schema.json"])
    api = kafes([{"tur": "runner", "catalog": str(RUNNER / "catalog"), "python": PY,
                  "calls": [{"name": ad, "version": surum, "sha": ozet, "stdin_b64": b64(jcs(v["input"]))} for v in vek]}])[0]
    if isinstance(api, dict):
        k.ek("runner-api", None, api.get("hata"))
        return k
    tablo, s, s2 = [], [], []
    for v, a in zip(vek, api):
        kod, govde = runner_cli(ad, surum, ozet, jcs(v["input"]))
        dogrudan = r[f"v:{v['id']}:1"]
        sema_disi = not girdi_dog.is_valid(v["input"])
        bek_isci = 0 if sema_disi else 1
        ok = (kod == v["expected_exit"] == dogrudan.get("exit") and govde == dogrudan.get("stdout") == jcs(v["expected"]) + b"\n"
              and a["exit"] == kod and base64.b64decode(a["stdout_b64"]) == govde and a["isci_baslatma"] == bek_isci)
        tablo.append({"vektor": v["id"], "komut": "skill-runner run <ad> <sürüm> <arşiv-sha256> (python -m skillchain.runner, gerçek alt süreç)",
                      "runner_cikis": kod, "runner_yanit_sha256": sha(govde), "dogrudan_cagri_yanit_sha256": sha(dogrudan.get("stdout", b"")),
                      "isci_baslatma": a["isci_baslatma"], "beklenen_isci": bek_isci, "neden": a["last_call"].get("cause"), "sonuc": "PASS" if ok else "FAIL"})
        if not ok:
            (s if v["expected_exit"] == 0 else s2).append(f"{v['id']}: Runner çıkış {kod} yanıt {govde[:100]!r} işçi {a['isci_baslatma']}")
    k.ek_veri["runner_kosulari"] = tablo
    nb = sum(v["expected_exit"] == 0 for v in vek)
    k.ek("gecerli-vektor-gercek-runner", not s and nb >= 1, s[:5] or f"{nb} geçerli vektör: gerçek alt süreçte Runner çıkış 0, yanıt baytları doğrudan paket çağrısıyla aynı, işçi her çağrıda bir kez başladı")
    sd = [v for v in vek if not girdi_dog.is_valid(v["input"])]
    k.ek("sema-disi-istek", not s2 and len(sd) >= 1, s2[:5] or f"{len(sd)} şema dışı istek: Runner INVALID_INPUT, çıkış 2, işçi açılmadı")
    alan = [v for v in vek if v["expected_exit"] == 2 and girdi_dog.is_valid(v["input"])]
    if alan:
        kotu = [t["vektor"] for t in tablo if t["vektor"] in [v["id"] for v in alan] and t["sonuc"] != "PASS"]
        k.ek("paket-alan-kurali-gercek-isci", not kotu, kotu or f"{len(alan)} şemaya uyan geçersiz girdi gerçek işçide koştu, hata yanıtı aynı")
    else:
        k.ek("paket-alan-kurali-gercek-isci", "SKIP", "pakette şemaya uyup işlevin reddettiği bir vektör yok; sınanacak sabit girdi tanımlı değil (SP05 gözlemine bakın)")
    k.ek("uygulama-arayuzu", "SKIP", "paket bir uygulamayla dağıtılmıyor (§7.2.5 son cümle uygulanamaz)")
    u = json.loads((KANIT / "ortak/runner-7.4.json").read_text())
    k.ek("runner-7.4-uyumluluk-kaniti", {"PASS": True, "FAIL": False}.get(u["durum"]), u["ozet"])
    k.ek_veri["ortak_kanit"] = ["kanit/ortak/runner-7.4.json"]
    k.ek_veri["runner"] = u["runner"]
    return k


def sp08(c):
    k = Kapi("SP08")
    ad, surum = c["ad"], c["surum"]
    if not URETIM or not (URETIM / "A").is_dir():
        k.ek("uretim-agaci", None, "üretici girdileri hazırlanmadı")
        return k
    oz = {}
    for i, (dal, ortam) in enumerate((("A", {"TZ": "UTC", "PYTHONHASHSEED": "0", "LANG": "C.UTF-8"}),
                                      ("B", {"TZ": "Pacific/Auckland", "PYTHONHASHSEED": "4242", "LANG": "tr_TR.UTF-8"}))):
        chain = URETIM / dal / "chain"
        hedef = chain / "catalog" / f"{ad}-{surum}.zip"
        if hedef.exists():
            hedef.unlink()
        p = subprocess.run(["unshare", "-n", "--", RPY, "-B", "fabrika/uret.py", ad], cwd=chain, capture_output=True, text=True,
                           env=dict(ortam, PATH="/usr/bin:/bin", HOME="/nonexistent"), timeout=300)
        oz[dal] = sha(hedef.read_bytes()) if p.returncode == 0 and hedef.is_file() else f"üretim başarısız (çıkış {p.returncode}): {(p.stdout + p.stderr)[-200:]}"
    k.ek_veri["uretimler"] = {"uretici": f"fabrika/uret.py @ {URETIM_COMMIT}", "A": oz["A"], "B": oz["B"], "denetlenen_zip": c["sha"],
                              "not": "iki ayrı çalışma dizini, ayrı süreç, ağsız; B'de saat dilimi, yerel ayar ve hash tohumu farklı"}
    if not all(re.fullmatch(r"[0-9a-f]{64}", v) for v in oz.values()):
        k.ek("iki-bagimsiz-uretim", None, f"üretici bu ortamda çalıştırılamadı: {oz}")
        return k
    k.ek("iki-bagimsiz-uretim", oz["A"] == oz["B"], f"A {oz['A']}, B {oz['B']}")
    k.ek("test-edilen-zip-ozeti", oz["A"] == c["sha"], f"üretilen {oz['A']}, denetlenen ve raporlanan {c['sha']}")
    kunye = c["m"]["denetim"]["producer_version"]
    k.ek("uretici-surumu", kunye == "0.2.0", f"künye producer_version {kunye}; kullanılan üretici 0.2.0")
    return k


# --------------------------------------------------------------------------------------------- rapor
def zaman():
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def paket(zyol):
    basla = zaman()
    ortak = json.loads((KANIT / "ortak/ortam.json").read_text())
    k1, c = sp01(zyol)
    ad, surum = c.get("ad"), c.get("surum")
    kimlik = f"{ad}-{surum}" if ad and surum and k1.durum != "FAIL" or (ad and surum and re.fullmatch(r"[a-z0-9-]+", str(ad))) else f"rejected-{c['sha'][:12]}"
    kapilar = {"SP01": k1}
    if k1.durum == "PASS":
        kapilar["SP02"] = sp02(c)
        kapilar["SP03"] = sp03(c)
    else:
        kapilar["SP02"] = engelli("SP02", "SP01", "künye/anatomi geçmeden köken denetimi yapılmadı")
        kapilar["SP03"] = engelli("SP03", "SP01", "künye/anatomi geçmeden lisans denetimi yapılmadı")
    statik = all(kapilar[x].durum == "PASS" for x in ("SP01", "SP02", "SP03"))
    kapilar["SP04"] = sp04(c) if k1.durum == "PASS" else engelli("SP04", "SP01", "künye okunamadan ortam eşleştirilemez")
    if statik and kapilar["SP04"].durum == "PASS":
        r = kosular(c)
        kapilar["SP05"] = sp05(c, r)
        kapilar["SP06"] = sp06(c, r)
        kapilar["SP07"] = sp07(c, r)
    else:
        eksik = ", ".join(x for x in ("SP01", "SP02", "SP03", "SP04") if kapilar[x].durum != "PASS")
        for x in ("SP05", "SP06", "SP07"):
            kapilar[x] = engelli(x, eksik, "§8: SP01–SP03 geçmeden aday kodu çalıştırılmaz; çalıştırmaya dayalı kapılar için SP04 zorunlu")
    kapilar["SP08"] = sp08(c) if k1.durum == "PASS" else engelli("SP08", "SP01", "aday kimliği doğrulanamadı")
    k9 = Kapi("SP09")
    k9.ek("usta-imza-bolge", None, "Tamamlanmamış onay: bu ZIP için usta onay kaydı, <ad>-<sürüm>.signature.json yayın imzası ve güvenilen dış anahtar kaydı denetçiye sunulmadı; "
          "denetçi imza, anahtar ya da onay üretmez (§9.2: fabrika kendi adına onay veremez). Bölge listesi boş (genel yayın başvurusu).")
    kapilar["SP09"] = k9
    dizin = KANIT / kimlik
    if dizin.exists():
        shutil.rmtree(dizin)
    checks = {}
    for x in sorted(kapilar):
        kanit = [kapilar[x].yaz(dizin)]
        for o in kapilar[x].ek_veri.get("ortak_kanit", []):
            kanit.append({"path": o, "sha256": sha((KOK / o).read_bytes())})
        checks[x] = {"status": kapilar[x].durum, "reason": kapilar[x].neden(), "evidence": kanit}
    d = [checks[x]["status"] for x in sorted(checks)]
    karar = "REJECTED" if "FAIL" in d else "BLOCKED" if "BLOCKED" in d[:8] else "TECHNICALLY_ACCEPTED" if d[8] == "BLOCKED" else "RELEASE_READY"
    assert karar != "RELEASE_READY"
    rapor = {"standard_version": c.get("m", {}).get("standard_version") if kimlik.startswith(str(ad)) else None,
             "name": ad if not kimlik.startswith("rejected") else None, "version": surum if not kimlik.startswith("rejected") else None,
             "archive_sha256": c["sha"], "decision": karar, "truth_level": c.get("duzey"),
             "started_at": basla, "completed_at": zaman(),
             "environment": {"platform": ortak["platform"], "python": ortak["python"], "producer": f"fabrika/uret.py {c.get('m', {}).get('denetim', {}).get('producer_version')} @ {URETIM_COMMIT}" if URETIM_COMMIT else None,
                             "validator": DENETCI + " sha256 " + sha(Path(__file__).read_bytes()), "agentskills_validator": ortak["agentskills_validator"],
                             "runner": ortak["runner"]},
             "checks": checks}
    RAPOR.mkdir(parents=True, exist_ok=True)
    (RAPOR / f"{kimlik}.validation.json").write_text(json.dumps(rapor, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    goz = {x: kapilar[x].gozlem for x in kapilar if kapilar[x].gozlem}
    print(kimlik, karar, " ".join(f"{x}={checks[x]['status']}" for x in sorted(checks)), flush=True)
    return kimlik, karar, {x: checks[x]["status"] for x in checks}, goz


if __name__ == "__main__":
    if sys.argv[1] == "paket":
        for z in sys.argv[2:]:
            paket(Path(z))
