"""github-blob-read paketini kurar (DENEY: paket canlı çağrıda api.github.com'a çıkar; vektörler ağsız).

Kullanım (chain/ dizininden):
    python ekosistem/api/paketle.py            # catalog-deney-ag/ altına arşivi yazar (catalog-deneysel yerel ELF adaptörüne ayrılmış)
    python ekosistem/api/paketle.py --denetle  # yeniden kurar, kayıtlı arşivle bayt bayt karşılaştırır

tool/main.py = tool/perform.py + skillchain/sozlesme.py + sarmalayici/ana.py (katalog paketleriyle aynı
sözleşme katmanı). Künyenin runtime ve lisans bölümleri sales-csv-read 0.1.1 künyesinden alınır (aynı
sarmalayıcı, aynı bağımlılıklar). Arşiv §9.1 gibi yazılır.
"""

import argparse
import hashlib
import io
import json
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHAIN = HERE.parent.parent
sys.path.insert(0, str(CHAIN))
from skillchain.sozlesme import jcs  # noqa: E402

SRC = HERE / "github-blob-read"
NAME = "github-blob-read"
VERSION = "0.2.0"
OUT = CHAIN / "catalog-deney-ag" / f"{NAME}-{VERSION}.zip"
BASE = CHAIN / "catalog" / "sales-csv-read-0.1.1.zip"

OWNER, REPO = "saydamonur2002-tech", "skillpack-factory"
BLOB = "27dc998f6cc3278cc7951fd07ed5ae7b6b440204"  # chain/fixture/sales.csv
YOK = "0" * 40
EMPTY = "e69de29bb2d1d6434b8b29ae775ad8c2e48c5391"  # boş blob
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


def files():
    sales = (CHAIN / "fixture" / "sales.csv").read_text(encoding="utf-8")
    expected = (
        "# Önceden belirlenmiş beklenen sonuçlar\n\n"
        "Bağımsız kıyas: git blob kimliği içeriğin SHA-1 özetidir (`blob <uzunluk>\\0<içerik>`, git'in nesne "
        "biçimi). Beklenen içerik depodaki `chain/fixture/sales.csv` dosyasıdır; özeti blob kimliğiyle aynıdır. Boş "
        f"blob kimliği `{EMPTY}` git'te sabittir.\n\n"
        "Vektörler ağ kapalıyken koşar: `recorded_response` GitHub'ın kayıtlı yanıtıdır (test fixture'ı). Kayıtlı "
        "yanıtla alınan sonuç gerçek GitHub koşusunun yerine geçmez; o koşu ayrı kanıttır "
        "(`chain/runs/deney-api/canli.json`).\n\n"
        f"- read: blob {BLOB}, kayıtlı 200 → status 200, content_text = chain/fixture/sales.csv\n"
        f"- empty-blob: blob {EMPTY}, kayıtlı 200 boş gövde → status 200, content_text \"\"\n"
        f"- missing-blob: blob {YOK}, kayıtlı 404 → status 404, content_text null (canlı GitHub da 404 döndü)\n"
        "- mismatch, status-201, body-on-404: kayıtlı yanıt canlı yanıt kurallarına uymuyor → INVALID_INPUT\n"
    ).encode("utf-8")
    ref = f"{NAME}@{VERSION}:references/expected-results.md"
    exp_sha = hashlib.sha256(expected).hexdigest()
    ok = lambda r: {"ok": True, "result": r}  # noqa: E731
    bad = {"ok": False, "error": {"code": "INVALID_INPUT", "message": "Girdi koşulları karşılanmadı."}}
    ind = lambda anchor: {"kind": "independent", "reference": f"{ref}#{anchor}", "sha256": exp_sha}  # noqa: E731
    con = {"kind": "contract", "reference": f"{NAME}@{VERSION}:schema/input.schema.json", "sha256": None}
    base_in = {"owner": OWNER, "repo": REPO}
    rec = lambda status, body: {"status": status, "body": body}  # noqa: E731
    vectors = [
        {"case": "typical", "covers": ["blob"], "id": "read",
         "input": {**base_in, "blob_sha": BLOB, "recorded_response": rec(200, sales)},
         "expected": ok({"status": 200, "content_text": sales}), "expected_exit": 0, "oracle": ind("read")},
        {"case": "boundary", "covers": ["missing-blob"], "id": "missing-blob",
         "input": {**base_in, "blob_sha": YOK, "recorded_response": rec(404, None)},
         "expected": ok({"status": 404, "content_text": None}), "expected_exit": 0, "oracle": ind("missing-blob")},
        {"case": "edge", "covers": ["empty-blob"], "id": "empty-blob",
         "input": {**base_in, "blob_sha": EMPTY, "recorded_response": rec(200, "")},
         "expected": ok({"status": 200, "content_text": ""}), "expected_exit": 0, "oracle": ind("empty-blob")},
        {"case": "invalid", "covers": [], "id": "missing", "input": {}, "expected": bad, "expected_exit": 2,
         "oracle": con},
        {"case": "invalid", "covers": [], "id": "extra-field", "input": {**base_in, "blob_sha": BLOB, "x": 1},
         "expected": bad, "expected_exit": 2, "oracle": con},
        {"case": "invalid", "covers": [], "id": "bad-sha", "input": {**base_in, "blob_sha": "ABC"},
         "expected": bad, "expected_exit": 2, "oracle": con},
        {"case": "invalid", "covers": [], "id": "dot-repo", "input": {"owner": OWNER, "repo": "..", "blob_sha": BLOB},
         "expected": bad, "expected_exit": 2, "oracle": con},
        {"case": "invalid", "covers": [], "id": "mismatch",
         "input": {**base_in, "blob_sha": BLOB, "recorded_response": rec(200, sales + "x")},
         "expected": bad, "expected_exit": 2, "oracle": ind("mismatch")},
        {"case": "invalid", "covers": [], "id": "status-201",
         "input": {**base_in, "blob_sha": YOK, "recorded_response": rec(201, None)},
         "expected": bad, "expected_exit": 2, "oracle": ind("mismatch")},
        {"case": "invalid", "covers": [], "id": "body-on-404",
         "input": {**base_in, "blob_sha": YOK, "recorded_response": rec(404, "x")},
         "expected": bad, "expected_exit": 2, "oracle": ind("mismatch")},
    ]
    main = ((SRC / "tool" / "perform.py").read_text(encoding="utf-8") + "\n\n"
            + (CHAIN / "skillchain" / "sozlesme.py").read_text(encoding="utf-8") + "\n\n"
            + (CHAIN / "sarmalayici" / "ana.py").read_text(encoding="utf-8"))
    base = read_archive(BASE)
    example = jcs({**base_in, "blob_sha": EMPTY, "recorded_response": rec(200, "")}).decode("utf-8")
    live = jcs({**base_in, "blob_sha": BLOB}).decode("utf-8")
    skill = (
        "---\nname: github-blob-read\n"
        "description: \"Read one git blob from a GitHub repository by its SHA-1 id over the GitHub REST API. "
        "A recorded response can be given instead, for offline tests.\"\n---\n\n# github-blob-read\n\n"
        "DENEY. Paket api.github.com'a HTTPS ile GET isteği atar. Anahtar taşımaz, okumaz. Ağ kapalı üretim ve "
        "doğrulama ortamı için girdi `recorded_response` (kayıtlı yanıt) alır; o zaman ağa çıkmaz ve kayıtlı yanıtı "
        "canlı yanıtın kurallarıyla denetler. Ayrıntı: SOURCE.md.\n\n"
        "[Girdi şeması](schema/input.schema.json) ve [çıktı şeması](schema/output.schema.json). Yanıt en çok 200000 "
        "bayt UTF-8 metin; içerik blob kimliğine karşı SHA-1 ile doğrulanır. HTTP 3xx/4xx/5xx yanıtı `status` ile, "
        "`content_text: null` olarak döner. Canlı çağrıda ağ hatası veya kimlik uyuşmazlığı INTERNAL_ERROR (çıkış 3); "
        "kayıtlı yanıtta aynı tutarsızlık INVALID_INPUT (çıkış 2).\n\n"
        "## Örnekler\n\nKayıtlı yanıtla, ağsız. `empty-blob` vektörü, çıkış kodu 0.\n\n```sh\n"
        f"printf '%s' '{example}' | python -B tool/main.py\necho \"$?\"\n```\n\n"
        "Canlı çağrı, ağ gerekir. `read` vektörüyle aynı sonucu verir.\n\n```sh\n"
        f"printf '%s' '{live}' | python -B tool/main.py\n```\n\n"
        "Eksik zorunlu alanlar. `INVALID_INPUT`, çıkış kodu 2.\n\n```sh\n"
        "printf '%s' '{}' | python -B tool/main.py\necho \"$?\"\n```\n\n## Kapsam kimlikleri\n\n"
        "- `blob` — read\n- `missing-blob` — missing-blob\n- `empty-blob` — empty-blob\n\n"
        "Kapsanmayan: canlı ağ yolu vektörlerle değil, ayrı gerçek koşu kanıtıyla sınanır.\n").encode("utf-8")
    source = (
        "# Kaynak\n\nÖzgün Skillpack uygulaması. Çalışan sembol: perform, tool/main.py.\n\n"
        "HTTP istemcisi: CPython standart kütüphanesi `urllib.request` (github.com/python/cpython, PSF-2.0), "
        "çalışma ortamının Python'u ile gelir; pakete kopyalanmadı. Seçim gerekçesi: requests ve httpx certifi "
        "(MPL-2.0) ister, PyGithub LGPL-3.0'dır; ikisi de §4 izin listesinde yok. urllib3 (MIT) uygun ama ek "
        "bağımlılık ve vekil kodu ister.\n\n## Standartla ilişki\n\n"
        "§6'nın ikinci paragrafı üretim ve doğrulama ortamını düzenler: orada ağ kapalıdır. Bu yüzden vektörler "
        "`recorded_response` ile ağsız koşar ve SHA-256 ile bağlı paket verisinden gelir. §6'nın son maddesine göre "
        "kayıtlı yanıtla alınan sonuç gerçek dış kaynak koşusunun yerine geçmez; gerçek GitHub koşusu ayrı kanıttır.\n\n"
        "Açık noktalar:\n\n"
        "- §1 tanımı paketi \"yerel ve ağsız çalıştırılabilen\" diye anar. Paket kayıtlı yanıtla ağsız çalışır; "
        "asıl işi (canlı okuma) ağ ister.\n"
        "- §6 birinci paragraf: dış veri örtük girdi olamaz. Hangi blob'un okunacağı açık girdidir ve içerik blob "
        "kimliğine bağlıdır; erişim ve hata durumu ise dış duruma bağlıdır.\n"
        "- Canlı çağrı vekil ve sertifika için çalışma ortamının ayarlarını kullanır.\n").encode("utf-8")
    teaching = ("# İş kuralı\n\nKural sürümü `0.2.0`.\n\nTek iş: verilen depo ve blob kimliği için blob içeriğini "
                "okumak. Ana makine sabit, yalnız GET, yönlendirme yok, en çok 200000 bayt. Kayıtlı yanıt verilirse "
                "ağa çıkılmaz, aynı kurallar kayıtlı yanıta uygulanır.\n\nİlk örnek `read`. Diğer durumlar "
                "[tests/vectors.json](tests/vectors.json) içinde.\n").encode("utf-8")
    out = {
        "LICENSE": LICENSE.encode("utf-8"),
        "NOTICE": b"Skillpack contributors \xc2\xb7 MIT. HTTP: CPython urllib (PSF-2.0), ortam bileseni.\n",
        "SKILL.md": skill, "SOURCE.md": source, "TEACHING.md": teaching,
        "references/expected-results.md": expected,
        "schema/input.schema.json": jfile(json.loads((SRC / "schema" / "input.schema.json").read_text(encoding="utf-8"))),
        "schema/output.schema.json": jfile(json.loads((SRC / "schema" / "output.schema.json").read_text(encoding="utf-8"))),
        "tests/test_contract.py": base["sales-csv-read/tests/test_contract.py"],
        "tests/vectors.json": jfile(vectors),
        "tool/main.py": main.encode("utf-8"),
    }
    manifest = json.loads(base["sales-csv-read/manifest.json"])
    manifest.update({"name": NAME, "version": VERSION, "input_partitions": ["blob"], "boundaries": ["missing-blob"],
                     "known_edge_cases": ["empty-blob"], "truth_level": "kismi", "source": None,
                     "files_sha256": {k: hashlib.sha256(v).hexdigest() for k, v in sorted(out.items())}})
    out["manifest.json"] = jfile(manifest)
    return {f"{NAME}/{k}": v for k, v in out.items()}


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--denetle", action="store_true")
    args = ap.parse_args(argv)
    data = write_archive(files())
    if args.denetle:
        same = OUT.read_bytes() == data
        print("ayni" if same else "FARKLI", hashlib.sha256(data).hexdigest())
        return 0 if same else 1
    OUT.write_bytes(data)
    print(OUT.name, hashlib.sha256(data).hexdigest())
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
