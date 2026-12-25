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
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHAIN = HERE.parent
sys.path.insert(0, str(CHAIN))
from skillchain.sozlesme import gecerli_mi, jcs  # noqa: E402

URETICI_SURUMU = "0.2.0"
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


# Yalın paketlerin içinde taşınan iki kitaplık (usta, 25 Ara 2026): GitHub'dan, etiketli commit'ten, değiştirilmeden.
YALIN_TASINAN = [
    {"ad": "rfc8785", "surum": "0.1.4", "depo": "https://github.com/trailofbits/rfc8785.py",
     "commit": "4d9b161f6054301d98d0566e813d020fb019ee10", "spdx": "Apache-2.0", "etkin_spdx": ["Apache-2.0"],
     "hak_sahibi": "Trail of Bits", "lisans_dosyalari": ["rfc8785-0.1.4-LICENSE"],
     "kok": "kaynaklar/rfc8785-4d9b161f6054301d98d0566e813d020fb019ee10", "dizin": "rfc8785"},
    {"ad": "fastjsonschema", "surum": "2.22.3", "depo": "https://github.com/horejsek/python-fastjsonschema",
     "commit": "9d3f5ee74d0749ef4abf695f370437aca5f9d56c", "spdx": "BSD-3-Clause", "etkin_spdx": ["BSD-3-Clause"],
     "hak_sahibi": "Copyright (c) 2018, Michal Horejsek", "lisans_dosyalari": ["fastjsonschema-2.22.3-LICENSE",
                                                                              "fastjsonschema-2.22.3-AUTHORS"],
     "kok": "kaynaklar/fastjsonschema-9d3f5ee74d0749ef4abf695f370437aca5f9d56c", "dizin": "fastjsonschema"},
]


def _json_coz_metni():
    """skillchain/sozlesme.py'nin json_coz bölümü, olduğu gibi (başından `def jcs` satırına kadar; jsonschema içe aktarımı hariç)."""
    metin = (CHAIN / "skillchain" / "sozlesme.py").read_text(encoding="utf-8")
    bolum = metin[:metin.index("def jcs(")]
    assert bolum.count("import jsonschema\n") == 1
    return bolum.replace("import jsonschema\n", "")


def denetle_tanim(t, girdi, cikti, vekt):
    kimlikler = t.BOLUMLER + t.SINIRLAR + t.UCLAR
    assert len(set(kimlikler)) == len(kimlikler), "kapsam kimliği birden çok listede"
    assert set(t.KAPSAM) == set(kimlikler), "SKILL.md kapsam açıklaması eksik"
    assert len({v["id"] for v in vekt}) == len(vekt), "yinelenen vektör kimliği"
    gerekli = {"typical": t.BOLUMLER, "boundary": t.SINIRLAR, "edge": t.UCLAR}
    for v in vekt:
        assert set(v["covers"]) <= set(kimlikler), v["id"]
        if v["case"] in gerekli:
            assert set(v["covers"]) & set(gerekli[v["case"]]), f"{v['id']}: covers kuralı"
        assert gecerli_mi(cikti, v["expected"]), f"{v['id']}: beklenen yanıt çıktı şemasına uymuyor"
        if v["case"] != "invalid":
            assert gecerli_mi(girdi, v["input"]), f"{v['id']}: girdi şemaya uymuyor"
    for kimlik in kimlikler:
        assert any(kimlik in v["covers"] for v in vekt), f"{kimlik}: vektör yok"
    if getattr(t, "TASINAN", None):   # taşınan kitaplıkla kurulan çıktı: beklenen, kitaplığı doğrudan çağıran ayrı betikten
        assert any(v["oracle"]["kind"] == "upstream" for v in vekt), "kaynak kıyası yok"
    elif getattr(t, "UPSTREAM", None) is None:  # §7.2.3: özgün işlevde en az bir bağımsız başarı vektörü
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


def files(ad):
    t = tanim_yukle(ad)
    assert t.AD == ad
    kaynak = HERE / "beceriler" / ad
    beklenen = t.BEKLENEN_MD.encode("utf-8")
    ref = f"{t.AD}@{t.SURUM}:references/expected-results.md"
    vekt = vektorler(t, ref, hashlib.sha256(beklenen).hexdigest())
    girdi = {"$schema": DRAFT, **t.GIRDI_SEMASI}
    cikti = cikti_semasi(t.SONUC_SEMASI)
    denetle_tanim(t, girdi, cikti, vekt)
    parcalar = [(HERE / g).read_text(encoding="utf-8") for g in t.GOMULU]
    yalin = getattr(t, "YALIN", False)   # yalnız Python'un kendisiyle çalışan paket: kitaplıksız sarmalayıcı
    parcalar += [(kaynak / "perform.py").read_text(encoding="utf-8")]
    parcalar += ([_json_coz_metni(), (CHAIN / "sarmalayici" / "yalin.py").read_text(encoding="utf-8")] if yalin else
                 [(CHAIN / "skillchain" / "sozlesme.py").read_text(encoding="utf-8"),
                  (CHAIN / "sarmalayici" / "ana.py").read_text(encoding="utf-8")])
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
    if yalin:
        # Çalışma zamanı kitaplıkları künyeden çıkar: runtime kapsamındaki bağımlılıklar ve onların ortam lisans bileşenleri.
        cikan = {d["component_id"] for d in manifest["runtime"]["dependencies"] if d["scope"] == "runtime"}
        manifest["runtime"]["dependencies"] = [d for d in manifest["runtime"]["dependencies"] if d["scope"] != "runtime"]
        manifest["license"]["components"] = [c for c in manifest["license"]["components"] if c["id"] not in cikan]
        out["tests/test_contract.py"] = (CHAIN / "sarmalayici" / "yalin_test.py").read_bytes()
    ek = getattr(t, "EK_BAGIMLILIK", [])
    if ek:
        # Ek çalışma profili: işlevi sağlayan üçüncü taraf dağıtım (ör. pypdf). Bileşen kapsamı `skill`;
        # tam lisans metni licenses/ altında, dağıtım sürüm ve SHA-256 ile künyede sabit (standart §3, §4.6).
        for b in ek:
            metin = (HERE / "lisanslar" / b["lisans_dosyasi"]).read_bytes()
            yol = f"licenses/{b['lisans_dosyasi']}"
            out[yol] = metin
            manifest["runtime"]["dependencies"].append({
                "component_id": b["ad"], "distribution": b["dagitim"], "name": b["ad"], "path": None,
                "scope": "runtime", "sha256": b["sha256"], "version": b["surum"]})
            manifest["license"]["components"].append({
                "declared_expression": b["spdx"], "effective_spdx": [b["spdx"]], "id": b["ad"], "paths": [],
                "scope": "skill", "texts": [yol]})
        manifest["runtime"]["dependencies"].sort(key=lambda d: d["name"])
        manifest["license"]["components"].sort(key=lambda c: c["id"])
        out["NOTICE"] = ("Skillpack contributors · MIT\n" + "".join(
            f"{b['ad']} {b['surum']} ({b['spdx']}), {b['hak_sahibi']}: çalışma zamanı bağımlılığı, pakete kopyalanmadı; "
            f"lisans metni licenses/{b['lisans_dosyasi']}. Değiştirilmedi.\n" for b in ek)
            + "Ortam bileşenleri (jsonschema, rfc8785 ve bağımlılıkları) künyenin license.components alanında.\n"
        ).encode("utf-8")
        out["LICENSE"] = (LICENSE + "\nÜçüncü taraf lisansları: licenses/ dizini ve NOTICE.\n").encode("utf-8")
    tasinan = getattr(t, "TASINAN", []) + (YALIN_TASINAN if yalin else [])
    if tasinan:
        # Paketin içinde taşınan kitaplık (usta, 24 Ara 2026: openpyxl paketlerin içine konur; ortama kurulmaz).
        # Dosyalar fabrika/kaynaklar altındaki değiştirilmemiş kopyadan vendor/<dizin>/ altına alınır; dağıtımın adı,
        # sürümü ve SHA-256'sı künyede, tam lisans metinleri licenses/ altında durur (standart §3, §4.4–§4.6).
        satirlar = []
        for b in tasinan:
            kok = HERE / b["kok"] / b["dizin"]
            for yol in sorted(p for p in kok.rglob("*") if p.is_file() and "__pycache__" not in p.parts):
                out[f"vendor/{b['dizin']}/{yol.relative_to(kok).as_posix()}"] = yol.read_bytes()
            metinler = []
            for l in b["lisans_dosyalari"]:
                out[f"licenses/{l}"] = (HERE / "lisanslar" / l).read_bytes()
                metinler.append(f"licenses/{l}")
            # Künyenin runtime.dependencies listesine YAZILMAZ: o liste ortamda kurulu olması gereken dağıtımlardır ve
            # Runner her birini işçi ortamında arar. Taşınan kitaplık paketin kendi dosyasıdır (files_sha256 içinde);
            # kimliği lisans bileşeninde (ad, sürüm, dağıtım özeti NOTICE ve SOURCE.md'de) durur.
            manifest["license"]["components"].append({
                "declared_expression": b["spdx"], "effective_spdx": b["etkin_spdx"], "id": b["ad"],
                "paths": [f"vendor/{b['dizin']}"], "scope": "skill", "texts": metinler})
            satirlar.append(f"{b['ad']} {b['surum']} ({b['spdx']}), {b['hak_sahibi']}: pakete kopyalandı (vendor/{b['dizin']}), "
                            f"değiştirilmedi; kaynak " + (f"{b['depo']} commit {b['commit']}" if b.get("commit") else
                                                         f"dağıtım {b['dagitim']} (SHA-256 {b['sha256']})") + "; lisans metni "
                            f"{', '.join(metinler)}.\n")
        manifest["license"]["components"].sort(key=lambda c: c["id"])
        out["NOTICE"] = ("Skillpack contributors · MIT\n" + "".join(satirlar)
                         + ("" if yalin else "Ortam bileşenleri (jsonschema, rfc8785 ve bağımlılıkları) künyenin "
                            "license.components alanında.\n")).encode("utf-8")
        out["LICENSE"] = (LICENSE + "\nÜçüncü taraf lisansları: licenses/ dizini ve NOTICE.\n").encode("utf-8")
        out["references/upstream-oracle.py"] = t.ORACLE_BETIK.encode("utf-8")
    manifest.update({
        "name": t.AD, "version": t.SURUM, "input_partitions": sorted(t.BOLUMLER), "boundaries": sorted(t.SINIRLAR),
        "known_edge_cases": sorted(t.UCLAR), "truth_level": t.DOGRULUK, "source": None, "usta_onayi": "pending",
        "denetim": {"producer_version": URETICI_SURUMU, "validator_version": manifest["denetim"]["validator_version"]},
        "files_sha256": None})
    up = getattr(t, "UPSTREAM", None)
    if up is not None:
        kok = HERE / up["yerel_kok"]
        kayitlar = []
        for f in up["files"]:
            veri = (kok / f["upstream_path"]).read_bytes()
            paket_yolu = f.get("package_path") or f"references/upstream/{f['upstream_path']}"
            if paket_yolu in out:
                assert out[paket_yolu] == veri, f"{paket_yolu}: kanıt baytları farklı"
            out[paket_yolu] = veri
            kayitlar.append({"package_path": paket_yolu, "role": f["role"], "sha256": hashlib.sha256(veri).hexdigest(),
                             "upstream_path": f["upstream_path"]})
        out["references/upstream-oracle.py"] = t.ORACLE_BETIK.encode("utf-8")
        manifest["implementation"] = {"kind": "upstream_adapted", "path": "tool/main.py", "symbol": "perform"}
        manifest["source"] = {"repository": up["repository"], "commit": up["commit"], "entry_path": up["entry_path"],
                              "symbol": up["symbol"], "files": sorted(kayitlar, key=lambda k: k["package_path"])}
        if up.get("lisans"):
            # Kaynak kodu pakete kopyalanan (dağıtım olarak kurulmayan) upstream: lisans bileşeni ve NOTICE burada yazılır.
            l = up["lisans"]
            kodlar = sorted(k["package_path"] for k in kayitlar if k["role"] == "code")
            metinler = sorted(k["package_path"] for k in kayitlar if k["role"] in ("license", "notice"))
            manifest["license"]["components"].append({
                "declared_expression": l["spdx"], "effective_spdx": [l["spdx"]], "id": l["ad"],
                "paths": ["tool/main.py"] + kodlar, "scope": "skill", "texts": metinler})
            manifest["license"]["components"].sort(key=lambda c: c["id"])
            out["NOTICE"] = (("".join(satirlar) if tasinan else "").join(["Skillpack contributors · MIT\n", ""]).encode("utf-8") + (
                             f"{l['ad']} ({l['spdx']}), {l['hak_sahibi']}: commit {up['commit']}; {l['kullanim']} "
                             f"Lisans ve bildirim metinleri: {', '.join(metinler)}.\n"
                             + l.get("bildirim", "")
                             + ("" if yalin else "Ortam bileşenleri (jsonschema, rfc8785 ve bağımlılıkları) künyenin "
                                "license.components alanında.\n")).encode("utf-8"))
            out["LICENSE"] = (LICENSE + "\nÜçüncü taraf lisansları: licenses/ dizini ve NOTICE.\n").encode("utf-8")
        out["SOURCE.md"] = (up["kaynak_md"] + "\n\n" + t.KAYNAK + "\n").encode("utf-8") if up.get("kaynak_md") else (
            f"# Kaynak\n\nUyarlanmış Skillpack uygulaması (`upstream_adapted`). Çalışan sembol: perform, tool/main.py. "
            f"Upstream: {up['repository']} commit `{up['commit']}`, giriş `{up['entry_path']}`, sembol `{up['symbol']}`; "
            f"aynı commit'ten dağıtılan wheel çalışma zamanı bağımlılığı olarak kurulur.\n\n"
            f"Eşleme ve değişiklikler: {up['esleme']}\n\n"
            "Doğruluk referansı: kaynak kıyası. Başarı vektörlerinin beklenenleri beceri koşusundan önce "
            "references/upstream-oracle.py ile, upstream sembolü ayrı bir süreçte doğrudan çağrılarak alındı. "
            "Yeniden çalıştırma: `python references/upstream-oracle.py` (pypdf kurulu ortamda).\n\n"
            f"{t.KAYNAK}\n").encode("utf-8")
    manifest["files_sha256"] = {k: hashlib.sha256(v).hexdigest() for k, v in sorted(out.items())}
    out["manifest.json"] = jfile(manifest)
    return t, {f"{t.AD}/{k}": v for k, v in out.items()}


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--denetle", action="store_true")
    ap.add_argument("adlar", nargs="+")
    args = ap.parse_args(argv)
    sonuc = 0
    for ad in args.adlar:
        t, uyeler = files(ad)
        veri = write_archive(uyeler)
        hedef = CATALOG / f"{t.AD}-{t.SURUM}.zip"
        if args.denetle:
            ayni = hedef.exists() and hedef.read_bytes() == veri
            print(hedef.name, "ayni" if ayni else "FARKLI", hashlib.sha256(veri).hexdigest())
            sonuc |= 0 if ayni else 1
        else:
            hedef.write_bytes(veri)
            print(hedef.name, hashlib.sha256(veri).hexdigest())
    return sonuc


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
