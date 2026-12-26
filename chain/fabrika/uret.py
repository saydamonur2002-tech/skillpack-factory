"""Fabrika üreticisi (sürüm 0.2.0): beceriler/<ad>/ kaynaklarından Standart v3.0.0 paketleri kurar.

Kullanım (chain/ dizininden):
    python fabrika/uret.py csv-table-read oee-calc     # catalog/ altına arşivleri yazar
    python fabrika/uret.py --denetle csv-table-read    # yeniden kurar, kayıtlı arşivle bayt bayt karşılaştırır

Her beceri dizininde iki dosya bulunur:
- perform.py: iş kuralı (yalnız standart kütüphane ve gömülen ortak dosyalar).
- tanim.py: künye kimlikleri, şemalar, belgeler ve beklenen sonuçları beceri koşusundan önce elle yazılmış
  vektörler. Beklenen sonuçlar paketin kendi çıktısından türetilmez.

tool/main.py = gömülen ortak dosyalar (ör. fabrika/tablo.py) + perform.py + skillchain/sozlesme.py +
sarmalayici/ana.py. Künyenin runtime ve lisans bölümleri sales-csv-read 0.1.1 künyesinden alınır (aynı
sarmalayıcı, aynı ortam bağımlılıkları). Arşiv §9.1 gibi yazılır: ZIP_STORED, sıralı adlar, 1980-01-01.
Üretici her vektörün girdisini girdi şemasıyla, beklenen yanıtını çıktı şemasıyla denetler.
"""

import argparse
import hashlib
import importlib.util
import io
import json
import jsonschema
import os
import re
import subprocess
import tempfile
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHAIN = HERE.parent
sys.path.insert(0, str(CHAIN))
from skillchain.sozlesme import gecerli_mi, jcs  # noqa: E402
from skillchain import vendor  # noqa: E402
from skillchain.runner import sema_denetle  # noqa: E402
from fabrika.bagimlilik import kilidi_denetle, wheel_al  # noqa: E402

URETICI_SURUMU = "0.2.0"
VENDOR_URETICI_SURUMU = "0.3.0"
SOURCE_URETICI_SURUMU = "0.4.0"
BASE = CHAIN / "catalog" / "sales-csv-read-0.1.1.zip"
CATALOG = CHAIN / "catalog"
DRAFT = "https://json-schema.org/draft/2020-12/schema"
HATA = {"ok": False, "error": {"code": "INVALID_INPUT", "message": "Girdi koşulları karşılanmadı."}}
LICENSE = ("MIT License\n\nCopyright (c) 2026 Skillpack contributors\n\n"
           "Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated "
           "documentation files (the \"Software\"), to deal in the Software without restriction, including without limitation "
           "the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to "
           "permit persons to whom the Software is furnished to do so, subject to the following conditions:\n\n"
           "The above copyright notice and this permission notice shall be included in all copies or substantial portions of "
           "the Software.\n\nTHE SOFTWARE IS PROVIDED \"AS IS\", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT "
           "NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT "
           "SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF "
           "CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN "
           "THE SOFTWARE.\n")
NOTICE = ("Skillpack contributors · MIT\n"
          "Pakette üçüncü taraf malzeme yok. Ortam bileşenleri (jsonschema, rfc8785 ve bağımlılıkları) künyenin "
          "license.components alanında.\n")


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


def jfile(value):
    return jcs(value) + b"\n"


def tanim_yukle(ad):
    yol = HERE / "beceriler" / ad / "tanim.py"
    spec = importlib.util.spec_from_file_location(f"tanim_{ad.replace('-', '_')}", yol)
    modul = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modul)
    return modul


def cikti_semasi(sonuc):
    hata = {"additionalProperties": False, "required": ["ok", "error"], "type": "object", "properties": {
        "ok": {"const": False},
        "error": {"additionalProperties": False, "required": ["code", "message"], "type": "object", "properties": {
            "code": {"enum": ["INPUT_TOO_LARGE", "INVALID_JSON", "INVALID_INPUT", "TIMEOUT", "RESOURCE_LIMIT",
                              "INTERNAL_ERROR"]},
            "message": {"maxLength": 256, "minLength": 1, "type": "string"}}}}}
    basari = {"additionalProperties": False, "required": ["ok", "result"], "type": "object",
              "properties": {"ok": {"const": True}, "result": sonuc}}
    return {"$schema": DRAFT, "type": "object", "oneOf": [basari, hata]}


def vektorler(t, ref, ref_sha):
    sonuc = []
    for v in t.VEKTORLER:
        kehanet = v["oracle"]
        if kehanet == "sozlesme":
            oracle = {"kind": "contract", "reference": f"{t.AD}@{t.SURUM}:SKILL.md", "sha256": None}
        elif kehanet.startswith("upstream:"):
            # Kaynak kıyası: beklenen, sabit commit'teki upstream sembolünün ayrı süreçte doğrudan çağrısından
            # beceri koşusundan önce alındı; betik references/upstream-oracle.py (standart §7.1).
            oracle = {"kind": "upstream", "reference": f"{t.AD}@{t.SURUM}:references/upstream-oracle.py#"
                      f"{kehanet.split(':', 1)[1]}", "sha256": hashlib.sha256(t.ORACLE_BETIK.encode("utf-8")).hexdigest()}
        else:
            oracle = {"kind": "independent", "reference": f"{ref}#{kehanet}", "sha256": ref_sha}
        hata = v["case"] == "invalid"
        sonuc.append({"id": v["id"], "case": v["case"], "covers": sorted(v.get("covers", [])), "input": v["input"],
                      "expected": HATA if hata else {"ok": True, "result": v["expected"]},
                      "expected_exit": 2 if hata else 0, "oracle": oracle})
    return sonuc


def denetle_tanim(t, girdi, cikti, vekt):
    kimlikler = t.BOLUMLER + t.SINIRLAR + t.UCLAR
    assert len(set(kimlikler)) == len(kimlikler), "kapsam kimliği birden çok listede"
    assert set(t.KAPSAM) == set(kimlikler), "SKILL.md kapsam açıklaması eksik"
    assert len({v["id"] for v in vekt}) == len(vekt), "yinelenen vektör kimliği"
    gerekli = {"typical": t.BOLUMLER, "boundary": t.SINIRLAR, "edge": t.UCLAR}
    for v in vekt:
        try:
            jcs(v["input"])
        except (ValueError, TypeError, UnicodeError) as exc:
            raise ValueError(f"{t.AD}/{v['id']}: vektör girdisi RFC 8785 ile kodlanamıyor; KUDÜS düzeltmesi gerekli ({exc})") from exc
        assert set(v["covers"]) <= set(kimlikler), v["id"]
        if v["case"] in gerekli:
            assert set(v["covers"]) & set(gerekli[v["case"]]), f"{v['id']}: covers kuralı"
        assert gecerli_mi(cikti, v["expected"]), f"{v['id']}: beklenen yanıt çıktı şemasına uymuyor"
        if v["case"] != "invalid":
            assert gecerli_mi(girdi, v["input"]), f"{v['id']}: girdi şemaya uymuyor"
    for kimlik in kimlikler:
        assert any(kimlik in v["covers"] for v in vekt), f"{kimlik}: vektör yok"
    if getattr(t, "UPSTREAM", None) is None:  # §7.2.3: özgün işlevde en az bir bağımsız başarı vektörü
        assert any(v["oracle"]["kind"] == "independent" and v["expected_exit"] == 0 for v in vekt), "bağımsız başarı yok"
    else:
        assert any(v["oracle"]["kind"] == "upstream" for v in vekt), "kaynak kıyası yok"


def skill_md(t, vekt):
    gecerli = next(v for v in vekt if v["id"] == t.ORNEK_GECERLI)
    gecersiz = next(v for v in vekt if v["id"] == t.ORNEK_GECERSIZ)
    kapsam = []
    for kimlik in t.BOLUMLER + t.SINIRLAR + t.UCLAR:
        ids = ", ".join(v["id"] for v in vekt if kimlik in v["covers"])
        kapsam.append(f"- `{kimlik}`: {t.KAPSAM[kimlik]} Vektör: {ids}.")
    bos = []
    for liste, ad in ((t.SINIRLAR, "boundaries"), (t.UCLAR, "known_edge_cases")):
        if not liste:
            bos.append(f"`{ad}` boş: {t.BOS_GEREKCE[ad]}")
    return (
        f"---\nname: {t.AD}\ndescription: \"{t.ACIKLAMA}\"\n---\n\n# {t.AD}\n\n{t.GOVDE}\n\n"
        "[Girdi şeması](schema/input.schema.json) ve [çıktı şeması](schema/output.schema.json).\n\n"
        "Hata davranışı: şemaya ya da yukarıdaki koşullara uymayan girdi `INVALID_INPUT` döndürür, çıkış kodu 2. "
        "Bozuk JSON `INVALID_JSON`, 65536 baytı aşan girdi `INPUT_TOO_LARGE` (çıkış 2). Beklenmeyen iç hata "
        "`INTERNAL_ERROR`, çıkış 3. Sınırlar künyenin `limits` alanında.\n\n"
        f"## Örnekler\n\nGeçerli çağrı, `{gecerli['id']}` vektörü. Çıkış kodu 0.\n\n```sh\n"
        f"printf '%s' '{jcs(gecerli['input']).decode('utf-8')}' | python -B tool/main.py\necho \"$?\"\n```\n\n"
        f"Geçersiz çağrı, `{gecersiz['id']}` vektörü. `INVALID_INPUT`, çıkış kodu 2.\n\n```sh\n"
        f"printf '%s' '{jcs(gecersiz['input']).decode('utf-8')}' | python -B tool/main.py\necho \"$?\"\n```\n\n"
        "## Kapsam kimlikleri\n\n" + "\n".join(kapsam) + "\n"
        + ("\n" + "\n".join(bos) + "\n" if bos else "")
        + (f"\n{t.KAPSANMAYAN}\n" if getattr(t, "KAPSANMAYAN", "") else "")
    ).encode("utf-8")


def _merge_dependency(manifest, dependency, component):
    """Temel kilitle aynı dağıtım varsa tek kayıtta çalışma kapsamına yükselt."""
    deps = manifest["runtime"]["dependencies"]
    components = manifest["license"]["components"]
    existing = next((d for d in deps if vendor.normalize(d["name"]) ==
                     vendor.normalize(dependency["name"])), None)
    if existing is not None:
        identity = ("version", "distribution", "sha256")
        if any(existing[k] != dependency[k] for k in identity):
            raise ValueError(f"{dependency['name']}: temel kilitle sürüm veya dağıtım çakışıyor")
        old_component = next(c for c in components if c["id"] == existing["component_id"])
        if old_component["scope"] != "environment":
            raise ValueError(f"{dependency['name']}: birden çok beceri bağımlılığı kaydı")
        if set(old_component["effective_spdx"]) != set(component["effective_spdx"]):
            raise ValueError(f"{dependency['name']}: temel kilitle lisans çakışıyor")
        deps.remove(existing)
        if not any(d["component_id"] == old_component["id"] for d in deps):
            components.remove(old_component)
    deps.append(dependency)
    components.append(component)


def files(ad, *, vendor_dir=None, offline=False, tanim=None):
    t = tanim if tanim is not None else tanim_yukle(ad)
    assert t.AD == ad
    kaynak = HERE / "beceriler" / ad
    beklenen = t.BEKLENEN_MD.encode("utf-8")
    ref = f"{t.AD}@{t.SURUM}:references/expected-results.md"
    vekt = vektorler(t, ref, hashlib.sha256(beklenen).hexdigest())
    girdi = {"$schema": DRAFT, **t.GIRDI_SEMASI}
    cikti = cikti_semasi(t.SONUC_SEMASI)
    sema_denetle(girdi)
    sema_denetle(cikti)
    denetle_tanim(t, girdi, cikti, vekt)
    parcalar = [(HERE / g).read_text(encoding="utf-8") for g in t.GOMULU]
    parcalar += [(kaynak / "perform.py").read_text(encoding="utf-8"),
                 (CHAIN / "skillchain" / "sozlesme.py").read_text(encoding="utf-8"),
                 (CHAIN / "sarmalayici" / "ana.py").read_text(encoding="utf-8")]
    base = read_archive(BASE)
    out = {
        "LICENSE": LICENSE.encode("utf-8"),
        "NOTICE": NOTICE.encode("utf-8"),
        "SKILL.md": skill_md(t, vekt),
        "SOURCE.md": ("# Kaynak\n\nÖzgün Skillpack uygulaması. Çalışan sembol: perform, tool/main.py.\n"
                      "Doğruluk referansı: [beklenen sonuçlar](references/expected-results.md), beceri koşusundan "
                      f"önce elle yazıldı.\n\n{t.KAYNAK}\n").encode("utf-8"),
        "TEACHING.md": (f"# İş kuralı\n\nKural sürümü `{t.SURUM}`.\n\n{t.OGRETI}\n\nİlk örnek `{t.ORNEK_GECERLI}`. "
                        "Diğer sınırlar ve beklenen sonuçlar [tests/vectors.json](tests/vectors.json) içinde vektör "
                        "kimlikleriyle kayıtlı.\n").encode("utf-8"),
        "references/expected-results.md": beklenen,
        "schema/input.schema.json": jfile(girdi),
        "schema/output.schema.json": jfile(cikti),
        "tests/test_contract.py": base["sales-csv-read/tests/test_contract.py"],
        "tests/vectors.json": jfile(vekt),
        "tool/main.py": "\n\n".join(parcalar).encode("utf-8"),
    }
    manifest = json.loads(base["sales-csv-read/manifest.json"])
    ek = getattr(t, "EK_BAGIMLILIK", [])
    bundled_notices = []
    if ek:
        # Ek çalışma profili: işlevi sağlayan üçüncü taraf dağıtım (ör. pypdf). Bileşen kapsamı `skill`;
        # tam lisans metni licenses/ altında, dağıtım sürüm ve SHA-256 ile künyede sabit (standart §3, §4.6).
        for b in ek:
            license_files = b.get("lisans_dosyalari") or [b["lisans_dosyasi"]]
            texts = []
            for filename in license_files:
                yol = f"licenses/{filename}"
                out[yol] = (HERE / "lisanslar" / filename).read_bytes()
                texts.append(yol)
            effective = b.get("effective_spdx") or [b["spdx"]]
            declared = b.get("declared_expression") or b["spdx"]
            dependency = {
                "component_id": b["ad"], "distribution": b["dagitim"], "name": b["ad"], "path": None,
                "scope": "runtime", "sha256": b["sha256"], "version": b["surum"]}
            if vendor_dir is not None:
                if not set(effective) <= vendor.ALLOWED_LICENSES:
                    raise ValueError(f"izin dışı lisans: {effective}")
                dependency["path"] = f"vendor/{b['dagitim']}"
                out[dependency["path"]] = wheel_al(dependency, vendor_dir, offline=offline)
            component = {"declared_expression": declared, "effective_spdx": effective, "id": b["ad"],
                         "paths": [dependency["path"]] if dependency["path"] else [],
                         "scope": "skill", "texts": texts}
            _merge_dependency(manifest, dependency, component)
            for bundled in b.get("bundled_components", []):
                bid = bundled["id"]
                if dependency["path"] is None or any(c["id"] == bid for c in manifest["license"]["components"]):
                    raise ValueError(f"{bid}: gömülü bileşen yolu veya kimliği geçersiz")
                filename = bundled["license_file"]
                if Path(filename).name != filename:
                    raise ValueError(f"{bid}: lisans dosya adı geçersiz")
                content = (HERE / "lisanslar" / filename).read_bytes()
                spdx = bundled["spdx"]
                if (hashlib.sha256(content).hexdigest() != bundled["license_sha256"]
                        or spdx not in vendor.ALLOWED_LICENSES or vendor._license_text_id(content) != spdx):
                    raise ValueError(f"{bid}: gömülü lisans metni doğrulanamadı")
                source_url = bundled["source_url"]
                identity = bundled["source_identity"]
                if (not source_url.startswith("https://") or "@" in source_url.split("/")[2]
                        or not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", identity)):
                    raise ValueError(f"{bid}: gömülü kaynak kimliği geçersiz")
                path = f"licenses/{filename}"
                out[path] = content
                out[f"references/{bid}-source.json"] = jfile(bundled)
                manifest["license"]["components"].append({
                    "id": bid, "scope": "skill", "declared_expression": spdx,
                    "effective_spdx": [spdx], "paths": [dependency["path"]], "texts": [path]})
                bundled_notices.append(f"{bid} {bundled['version']} ({spdx}), {bundled['owner']}: "
                                       f"{b['ad']} wheel içinde; kaynak {source_url} {identity}; lisans {path}.\n")
        manifest["runtime"]["dependencies"].sort(key=lambda d: d["name"])
        manifest["license"]["components"].sort(key=lambda c: c["id"])
        out["NOTICE"] = ("Skillpack contributors · MIT\n" + "".join(
            f"{b['ad']} {b['surum']} ({b.get('declared_expression') or b['spdx']}), {b['hak_sahibi']}: çalışma zamanı bağımlılığı, "
            + ("vendor/ altında sabit wheel; " if vendor_dir is not None else "pakete kopyalanmadı; ")
            + "lisans metni " + ", ".join(f"licenses/{f}" for f in
                (b.get("lisans_dosyalari") or [b["lisans_dosyasi"]])) + ". Değiştirilmedi.\n" for b in ek)
            + "".join(bundled_notices)
            + "Ortam bileşenleri (jsonschema, rfc8785 ve bağımlılıkları) künyenin license.components alanında.\n"
        ).encode("utf-8")
        out["LICENSE"] = (LICENSE + "\nÜçüncü taraf lisansları: licenses/ dizini ve NOTICE.\n").encode("utf-8")
    manifest.update({
        "name": t.AD, "version": t.SURUM, "input_partitions": sorted(t.BOLUMLER), "boundaries": sorted(t.SINIRLAR),
        "known_edge_cases": sorted(t.UCLAR), "truth_level": t.DOGRULUK, "source": None, "usta_onayi": "pending",
        "denetim": {"producer_version": VENDOR_URETICI_SURUMU if ek and vendor_dir is not None else URETICI_SURUMU, "validator_version": manifest["denetim"]["validator_version"]},
        "files_sha256": None})
    up = getattr(t, "UPSTREAM", None)
    if up is not None:
        kok = HERE / up["yerel_kok"]
        source_component = up.get("component")
        kayitlar = []
        for f in up["files"]:
            veri = (kok / f["upstream_path"]).read_bytes()
            paket_yolu = f.get("package_path")
            if paket_yolu is None:
                if f["role"] in ("license", "notice") and source_component:
                    paket_yolu = f"licenses/{source_component['id']}/{f['upstream_path']}"
                else:
                    paket_yolu = f"references/upstream/{f['upstream_path']}"
            if paket_yolu in out:
                assert out[paket_yolu] == veri, f"{paket_yolu}: kanıt baytları farklı"
            out[paket_yolu] = veri
            kayitlar.append({"package_path": paket_yolu, "role": f["role"], "sha256": hashlib.sha256(veri).hexdigest(),
                             "upstream_path": f["upstream_path"]})
        out["references/upstream-oracle.py"] = t.ORACLE_BETIK.encode("utf-8")
        manifest["implementation"] = {"kind": "upstream_adapted", "path": "tool/main.py", "symbol": "perform"}
        manifest["source"] = {"repository": up["repository"], "commit": up["commit"], "entry_path": up["entry_path"],
                              "symbol": up["symbol"], "files": sorted(kayitlar, key=lambda k: k["package_path"])}
        if source_component:
            # Kaynaktan alınan çekirdek ayrı bir bileşendir; uygulamanın kullanılmayan wheel'leri gerekli değildir.
            bid = source_component["id"]
            if any(c["id"] == bid for c in manifest["license"]["components"]):
                raise ValueError(f"yinelenen kaynak bileşeni: {bid}")
            texts = sorted(k["package_path"] for k in kayitlar if k["role"] in ("license", "notice"))
            paths = sorted(k["package_path"] for k in kayitlar if k["role"] not in ("license", "notice"))
            effective = source_component.get("effective_spdx") or [source_component["spdx"]]
            declared = source_component.get("declared_expression") or source_component["spdx"]
            choices = vendor._license_choices(vendor._license_tokens(declared))
            recognized = {vendor._license_text_id(out[k["package_path"]]) for k in kayitlar if k["role"] == "license"}
            if (not effective or not set(effective) <= vendor.ALLOWED_LICENSES or
                    frozenset(s.casefold() for s in effective) not in choices or
                    not set(effective) <= recognized or not paths or
                    any(not p.startswith("licenses/") for p in texts) or
                    any(not p.startswith("references/upstream/") for p in paths)):
                raise ValueError(f"{bid}: kaynak lisansı veya kanıt yolları doğrulanamadı")
            manifest["license"]["components"].append({"id": bid, "scope": "skill", "declared_expression": declared,
                "effective_spdx": effective, "paths": sorted([*paths, "tool/main.py"]), "texts": texts})
            manifest["license"]["components"].sort(key=lambda c: c["id"])
            manifest["denetim"]["producer_version"] = SOURCE_URETICI_SURUMU
            out["LICENSE"] = (LICENSE + "\nÜçüncü taraf lisansları: licenses/ dizini ve NOTICE.\n").encode("utf-8")
            notice = out["NOTICE"].decode("utf-8").replace("Pakette üçüncü taraf malzeme yok. ", "")
            out["NOTICE"] = (notice + f"{bid} ({declared}), {source_component['hak_sahibi']}: kaynak bileşeni. "
                             f"Lisans ve bildirim: {', '.join(texts)}. Değişiklikler: {up['esleme']}\n").encode("utf-8")
            runtime_names = ", ".join(f"{b['ad']}=={b['surum']}" for b in ek) or "standart kütüphane"
            runtime_text = f"Kaynak çekirdek tool/main.py içinde kullanılır. Çalışma bağımlılıkları: {runtime_names}."
            oracle_environment = up["oracle_environment"]
        else:
            # Önceki wheel tabanlı adayların baytları korunur; kaynak lisansı wheel kaydına bağlıdır.
            if not any(k["role"] == "license" and any(k["package_path"] in c["texts"] for c in manifest["license"]["components"])
                       for k in kayitlar):
                raise ValueError("upstream kaynak lisansı bir bileşene bağlı olmalı")
            runtime_text = "aynı commit'ten dağıtılan wheel çalışma zamanı bağımlılığı olarak kurulur."
            oracle_environment = ", ".join(b["ad"] for b in ek) + " kurulu ortamda"
        out["SOURCE.md"] = (
            f"# Kaynak\n\nUyarlanmış Skillpack uygulaması (`upstream_adapted`). Çalışan sembol: perform, tool/main.py. "
            f"Upstream: {up['repository']} commit `{up['commit']}`, giriş `{up['entry_path']}`, sembol `{up['symbol']}`; "
            f"{runtime_text}\n\n"
            f"Eşleme ve değişiklikler: {up['esleme']}\n\n"
            "Doğruluk referansı: kaynak kıyası. Başarı vektörlerinin beklenenleri beceri koşusundan önce "
            "references/upstream-oracle.py ile, upstream sembolü ayrı bir süreçte doğrudan çağrılarak alındı. "
            f"Yeniden çalıştırma: `python references/upstream-oracle.py` ({oracle_environment}).\n\n"
            f"{t.KAYNAK}\n").encode("utf-8")
    manifest["files_sha256"] = {k: hashlib.sha256(v).hexdigest() for k, v in sorted(out.items())}
    if vendor_dir is not None:
        kilidi_denetle(manifest, out)
    out["manifest.json"] = jfile(manifest)
    return t, {f"{t.AD}/{k}": v for k, v in out.items()}


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--denetle", action="store_true")
    ap.add_argument("--vendor-dir", type=Path, help="EK_BAGIMLILIK wheel önbelleği; eksik wheel üretimde indirilir")
    ap.add_argument("--offline", action="store_true", help="wheel yalnız belirtilen önbellekten alınır")
    ap.add_argument("--cikti", type=Path, default=CATALOG, help="aday arşiv dizini")
    ap.add_argument("adlar", nargs="+")
    args = ap.parse_args(argv)
    sonuc = 0
    for ad in args.adlar:
        try:
            sonuc |= produce_one(ad, args)
        except (ValueError, OSError, KeyError, AssertionError, zipfile.BadZipFile, subprocess.CalledProcessError,
                jsonschema.SchemaError) as exc:
            print(f"{ad}: {exc}", file=sys.stderr)
            sonuc = 1
    return sonuc


def produce_one(ad, args):
    t = tanim_yukle(ad)
    hedef = args.cikti / f"{t.AD}-{t.SURUM}.zip"
    vendor_dir = args.vendor_dir
    if args.denetle and not hedef.exists():
        print(f"{hedef.name}: arşiv bulunamadı", file=sys.stderr)
        return 1
    # Yeni sürümlerde özel bağımlılıklar paket içinde taşınır. Mevcut
    # arşivlerin kimliği ve önceki üretim biçimi korunur.
    if vendor_dir is None and getattr(t, "EK_BAGIMLILIK", []):
        if not hedef.exists():
            vendor_dir = HERE / ".wheelhouse"
        else:
            eski = read_archive(hedef)
            manifest = json.loads(eski[f"{t.AD}/manifest.json"])
            if any(d.get("path") for d in manifest["runtime"]["dependencies"]):
                vendor_dir = HERE / ".wheelhouse"
                vendor_dir.mkdir(parents=True, exist_ok=True)
                for d in manifest["runtime"]["dependencies"]:
                    if d.get("path"):
                        data = eski[f"{t.AD}/{d['path']}"]
                        vendor.wheel_files(data, d)
                        cache = vendor_dir / d["distribution"]
                        if not cache.exists():
                            cache.write_bytes(data)
    t, uyeler = files(ad, vendor_dir=vendor_dir, offline=args.offline, tanim=t)
    veri = write_archive(uyeler)
    hedef = args.cikti / f"{t.AD}-{t.SURUM}.zip"
    if args.denetle:
        ayni = hedef.exists() and hedef.read_bytes() == veri
        print(hedef.name, "ayni" if ayni else "FARKLI", hashlib.sha256(veri).hexdigest())
        return 0 if ayni else 1
    else:
        if vendor_dir is not None and hedef.exists() and hedef.read_bytes() != veri:
            print(f"{hedef.name}: farklı arşiv zaten var; yeni beceri sürümü gerekli", file=sys.stderr)
            return 1
        hedef.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=hedef.parent, prefix=".candidate-", delete=False) as tmp:
            tmp.write(veri)
            temp_path = Path(tmp.name)
        try:
            temp_path.chmod(0o644)
            if vendor_dir is None:
                os.replace(temp_path, hedef)
            else:
                try:
                    os.link(temp_path, hedef)
                except FileExistsError:
                    if hedef.read_bytes() != veri:
                        raise ValueError("aynı kimlikte farklı arşiv zaten var; yeni sürüm gerekli")
        finally:
            temp_path.unlink(missing_ok=True)
        print(hedef.name, hashlib.sha256(veri).hexdigest())
        return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
