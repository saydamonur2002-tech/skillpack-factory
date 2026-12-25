"""Grist hesap işlevlerinden skillpack tanımı kurar (Uygulamasız Linux; usta, 25 Aralık 2026).

Kaynak: gristlabs/grist-core, sabit commit, sandbox/grist/functions/. Her işlev ayrı paket, tek iş.
- İşlevin kodu ve kullandığı yardımcılar kaynaktan satır satır, değiştirilmeden alınır.
- Örnekler yalnız kaynağın açıklamasından (docstring) okunur; elle örnek yazılmaz.
- Paketlenmeyenler nedeniyle listelenir (dokum()).
Kullanım: python fabrika/grist_ortak.py dokum <dosya.py>   |   python fabrika/grist_ortak.py yaz <dosya.py>
"""
import ast
import doctest
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
COMMIT = "feea36f89ac0a73d72fe7e2e952f8122e7408fc6"
YEREL = "kaynaklar/grist-core-" + COMMIT
ISLEVLER = "sandbox/grist/functions"
KOK = HERE / YEREL / ISLEVLER
SURUM = "0.1.0"
# Her çağrıda başka sonuç verebilen ya da ağ isteyen standart kütüphane modülleri.
BELIRSIZ = {"random", "uuid", "time", "secrets", "os"}
AG = {"urllib", "requests", "socket", "http"}

_D = {"type": ["number", "string", "boolean", "null"]}
_D1 = {"type": "array", "items": _D}
ARGUMAN = {"anyOf": [_D, {"type": "array", "items": {"anyOf": [_D, _D1]}}]}


class Dosya:
    def __init__(self, ad):
        self.ad = ad
        self.satirlar = (KOK / ad).read_text(encoding="utf-8").split("\n")
        self.agac = ast.parse("\n".join(self.satirlar))
        self.ust, self.ithal = {}, {}
        for d in self.agac.body:
            if isinstance(d, (ast.FunctionDef, ast.ClassDef)):
                self.ust[d.name] = d
            elif isinstance(d, ast.Assign):
                for h in d.targets:
                    for n in ast.walk(h):
                        if isinstance(n, ast.Name):
                            self.ust[n.id] = d
            elif isinstance(d, ast.Import):
                for a in d.names:
                    self.ithal[a.asname or a.name.split(".")[0]] = (d, a.name.split(".")[0], None)
            elif isinstance(d, ast.ImportFrom) and d.module != "__future__":
                for a in d.names:
                    self.ithal[a.asname or a.name] = (d, (d.module or "").split(".")[0], (d.module, a.name, d.level))

    def metin(self, dugum):
        bas = min([dugum.lineno] + [s.lineno for s in getattr(dugum, "decorator_list", [])])
        return bas, dugum.end_lineno, "\n".join(self.satirlar[bas - 1:dugum.end_lineno])


_dosyalar = {}


def dosya(ad):
    if ad not in _dosyalar:
        _dosyalar[ad] = Dosya(ad)
    return _dosyalar[ad]


def _adlar(dugum):
    return ({n.id for n in ast.walk(dugum) if isinstance(n, ast.Name)}
            | {n.value.id for n in ast.walk(dugum) if isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name)})


def _kardes(ithal_kaydi):
    """İçe aktarım aynı klasördeki bir işlev dosyasını gösteriyorsa (dosya adı, ad); değilse None."""
    _d, _kok, ayrinti = ithal_kaydi
    if ayrinti is None:
        return None
    modul, ad, duzey = ayrinti
    son = (modul or "").split(".")[-1]
    if (duzey == 1 or (modul or "").startswith("functions.")) and (KOK / f"{son}.py").exists():
        return f"{son}.py", ad
    return None


def kapanis(dosya_adi, ad):
    """İşlevin kullandığı her şey: [(dosya, ad)] bağımlılık önce; ithal satırları; engeller (paketlemeye engel nedenler)."""
    sira, gorulen, ithaller, engeller = [], set(), [], []

    def gez(da, a):
        if (da, a) in gorulen:
            return
        gorulen.add((da, a))
        f = dosya(da)
        if a not in f.ust:
            engeller.append(f"{da}:{a} bulunamadı")
            return
        d = f.ust[a]
        for s in getattr(d, "decorator_list", []):
            if ast.unparse(s) == "unimplemented":
                engeller.append("kaynakta uygulanmamış (@unimplemented)")
        for b in sorted(_adlar(d)):
            if b == a:
                continue
            if b in f.ust:
                gez(da, b)
            elif b in f.ithal:
                k = _kardes(f.ithal[b])
                if k:
                    gez(*k)
                    continue
                dugum, kok_modul, ayrinti = f.ithal[b]
                if kok_modul in BELIRSIZ:
                    engeller.append(f"her çağrıda başka sonuç verebilir ({kok_modul})")
                elif kok_modul in AG:
                    engeller.append(f"ağ ister ({kok_modul})")
                elif kok_modul == "functions" or (ayrinti and ayrinti[2]):
                    engeller.append(f"Grist'in kendi modülünü ister ({ast.unparse(dugum)})")
                elif kok_modul not in sys.stdlib_module_names:
                    engeller.append(f"dış kitaplık ya da Grist'in kendi nesnesi ({kok_modul})")
                else:
                    satir = "\n".join(f.satirlar[dugum.lineno - 1:dugum.end_lineno])
                    if satir not in ithaller:
                        ithaller.append(satir)
        sira.append((da, a))

    gez(dosya_adi, ad)
    return sira, ithaller, sorted(set(engeller))


def islevler(dosya_adi):
    f = dosya(dosya_adi)
    return [a for a, d in f.ust.items() if isinstance(d, ast.FunctionDef) and a[0] != "_" and a.upper() == a]


def _json_olur(v, derinlik=0):
    if v is None or isinstance(v, (bool, str)):
        return True
    if isinstance(v, int):
        return abs(v) <= 2 ** 53 - 1
    if isinstance(v, float):
        return math.isfinite(v)
    if isinstance(v, list) and derinlik < 2:
        return all(_json_olur(x, derinlik + 1) for x in v)
    return False


def ornekler(dosya_adi, ad):
    """Kaynağın açıklamasındaki örnekler. Döner: (aktarılan [{no, kaynak, istek, beklenen}], aktarılamayan [(no, kaynak, neden)])."""
    f = dosya(dosya_adi)
    d = f.ust[ad]
    belge = ast.get_docstring(d) or ""
    a = d.args
    adlar = [x.arg for x in a.args]
    zorunlu = adlar[:len(adlar) - len(a.defaults)]
    var = a.vararg.arg if a.vararg else None
    olan, olmayan = [], []
    for no, o in enumerate(doctest.DocTestParser().get_examples(belge), 1):
        kaynak = o.source.strip()
        try:
            cagri = ast.parse(kaynak, mode="eval").body
            assert isinstance(cagri, ast.Call) and isinstance(cagri.func, ast.Name) and cagri.func.id == ad, "çağrı bu işlevin yalın çağrısı değil"
            assert o.exc_msg is None, "örnek hata bekliyor"
            assert not o.options, "örnek doctest seçeneği kullanıyor"
            try:
                konum = [ast.literal_eval(x) for x in cagri.args]
                adli = {k.arg: ast.literal_eval(k.value) for k in cagri.keywords}
            except Exception:
                raise AssertionError("argüman JSON'a çevrilebilen bir sabit değil")
            try:
                beklenen = ast.literal_eval(o.want.strip())
            except Exception:
                raise AssertionError("sonuç JSON'a çevrilebilen bir sabit değil")
            istek = {}
            for p, v in zip(adlar, konum):
                istek[p] = v
            fazla = konum[len(adlar):]
            if fazla:
                assert var, "fazla argüman"
                istek[var] = fazla
            for k, v in adli.items():
                assert k in adlar and k not in istek, "adlı argüman uymuyor"
                istek[k] = v
            assert all(p in istek for p in zorunlu), "zorunlu argüman eksik"
            verilen = [p in istek for p in adlar]
            assert not (var and istek.get(var) and not all(verilen)), "değişken argüman öncesinde atlanan argüman"
            assert all(_json_olur(v) for p, v in istek.items() if p != var) and all(_json_olur(v) for v in istek.get(var, [])), \
                "argüman JSON'da gösterilemiyor"
            assert _json_olur(beklenen), "sonuç JSON'da gösterilemiyor"
            olan.append({"no": no, "kaynak": kaynak, "istek": istek, "beklenen": beklenen, "kaynak_sonuc": o.want.strip()})
        except AssertionError as e:
            olmayan.append((no, kaynak, str(e)))
        except SyntaxError:
            olmayan.append((no, kaynak, "tek ifade değil"))
    return olan, olmayan


def imza(dosya_adi, ad):
    d = dosya(dosya_adi).ust[ad]
    a = d.args
    adlar = [x.arg for x in a.args]
    n = len(adlar) - len(a.defaults)
    engel = "yalnız adla verilen ya da ** argümanı var" if (a.kwonlyargs or a.kwarg or a.posonlyargs) else None
    return adlar[:n], adlar[n:], (a.vararg.arg if a.vararg else None), ast.unparse(a), engel


def perform_metni(dosya_adi, ad):
    sira, ithaller, _ = kapanis(dosya_adi, ad)
    zorunlu, secmeli, var, _imza, _ = imza(dosya_adi, ad)
    parca = [f"# Bu dosyadaki işlevler gristlabs/grist-core deposundan (commit {COMMIT}, Apache-2.0,",
             "# Copyright 2014-2022 Grist Labs Inc.) satır satır, değiştirilmeden alınmıştır. Yalnız perform bu paketindir."]
    parca += ithaller + [""]
    for da, a in sira:
        bas, son, metin = dosya(da).metin(dosya(da).ust[a])
        parca += ["", f"# ---- {ISLEVLER}/{da}, satır {bas}-{son}", metin, ""]
    parca += ["", "def perform(request):", f"    # Komut kaynakta yazdığı gibi çağrılır: {ad}({_imza})."]
    if var:
        konum = "".join(f"request[{p!r}], " for p in zorunlu + secmeli)
        parca.append(f"    return {{\"value\": {ad}({konum}*request.get({var!r}, []))}}")
    elif secmeli:
        konum = "".join(f"request[{p!r}], " for p in zorunlu)
        parca.append(f"    return {{\"value\": {ad}({konum}**{{k: request[k] for k in {secmeli!r} if k in request}})}}")
    else:
        parca.append(f"    return {{\"value\": {ad}({', '.join(f'request[{p!r}]' for p in zorunlu)})}}")
    return "\n".join(parca) + "\n"


def satir_araliklari(dosya_adi, ad):
    sira, _, _ = kapanis(dosya_adi, ad)
    return [(da, a) + dosya(da).metin(dosya(da).ust[a])[:2] for da, a in sira]


def paket_adi(ad):
    return "grist-" + ad.lower().replace("_", "-")


def durum(dosya_adi, ad):
    """(paketlenir mi, neden)."""
    _, _, engeller = kapanis(dosya_adi, ad)
    engel = imza(dosya_adi, ad)[4]
    if engel:
        engeller = engeller + [engel]
    if engeller:
        return "paketlenmez", "; ".join(engeller)
    olan, olmayan = ornekler(dosya_adi, ad)
    if not olan:
        return "örneksiz", ("kaynakta örnek yok" if not olmayan else
                            "kaynaktaki örneklerin hiçbiri JSON'a aktarılamıyor: " + "; ".join(sorted({n for _, _, n in olmayan})))
    return "paketlenir", ""


ORACLE_BETIK = r'''"""Kaynak kıyası: örnekler ve beklenen sonuçları kaynak dosyadaki açıklamadan (docstring) okunur.
Çalıştırma (paket kökünden): python references/upstream-oracle.py <İŞLEV> [kaynak dosya]"""
import ast
import doctest
import json
import sys
from pathlib import Path


def ornekler(yol, ad):
    agac = ast.parse(Path(yol).read_text(encoding="utf-8"))
    islev = next(d for d in agac.body if isinstance(d, ast.FunctionDef) and d.name == ad)
    for no, o in enumerate(doctest.DocTestParser().get_examples(ast.get_docstring(islev) or ""), 1):
        yield {"no": no, "kaynak": o.source.strip(), "beklenen": o.want.strip()}


if __name__ == "__main__":
    for o in ornekler(sys.argv[2], sys.argv[1]):
        print(json.dumps(o, ensure_ascii=False))
'''


def tanim(dosya_adi, ad, surum=SURUM):
    """uret.py'nin beklediği tanım alanları."""
    f = dosya(dosya_adi)
    d = f.ust[ad]
    zorunlu, secmeli, var, imza_metni, _ = imza(dosya_adi, ad)
    olan, olmayan = ornekler(dosya_adi, ad)
    assert durum(dosya_adi, ad)[0] == "paketlenir", (ad, durum(dosya_adi, ad))
    araliklar = satir_araliklari(dosya_adi, ad)
    dosyalar = sorted({da for da, *_ in araliklar})
    belge = ast.get_docstring(d) or ""
    ilk = " ".join(belge.split("\n\n")[0].split())
    paket = paket_adi(ad)
    alinan = "; ".join(f"{da} satır {bas}-{son} (`{a}`)" for da, a, bas, son in araliklar)
    ozellik = {p: ARGUMAN for p in zorunlu + secmeli}
    if var:
        ozellik[var] = {"type": "array", "items": ARGUMAN}
    vekt = [{"id": f"ornek-{o['no']}", "case": "typical", "covers": ["ornek"], "oracle": f"upstream:ornek-{o['no']}",
             "input": o["istek"], "expected": {"value": o["beklenen"]}} for o in olan]
    vekt.append({"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
                 "input": {**olan[0]["istek"], "bildirilmemis_alan": 1}})
    if zorunlu:
        vekt.append({"id": "missing", "case": "invalid", "oracle": "sozlesme", "input": {}})
    tablo = "\n".join(f"| ornek-{o['no']} | `{o['kaynak']}` | `{o['kaynak_sonuc']}` |" for o in olan)
    aktarilmayan = ("\n\n## Kaynakta olup vektöre aktarılamayan örnekler\n\n" + "\n".join(
        f"- {no}. `{k}`: {n}." for no, k, n in olmayan)) if olmayan else ""
    return {
        "AD": paket, "SURUM": surum, "GOMULU": [], "YALIN": True, "DOGRULUK": "sozlesme",
        "UPSTREAM": {
            "repository": "https://github.com/gristlabs/grist-core", "commit": COMMIT,
            "entry_path": f"{ISLEVLER}/{dosya_adi}", "symbol": ad, "yerel_kok": YEREL,
            "esleme": f"perform isteğin alanlarını `{ad}({imza_metni})` çağrısına verir ve sonucu `value` alanında döndürür.",
            "files": [{"upstream_path": "LICENSE.txt", "role": "license", "package_path": "licenses/grist-core-LICENSE.txt"},
                      {"upstream_path": "NOTICE.txt", "role": "notice", "package_path": "licenses/grist-core-NOTICE.txt"}]
                     + [{"upstream_path": f"{ISLEVLER}/{da}", "role": "code"} for da in dosyalar],
            "lisans": {"ad": "grist-core", "spdx": "Apache-2.0", "hak_sahibi": "Copyright 2014-2022 Grist Labs Inc.",
                       "kullanim": (f"{ad} ve kullandığı işlevler tool/main.py içine satır satır, değiştirilmeden kopyalandı; "
                                    "kaynak dosyaların tamamı kanıt olarak references/upstream/ altında."),
                       "bildirim": ("Grist Software. Copyright 2014-2022 Grist Labs Inc. This product includes software "
                                    "developed at Grist Labs Inc. (https://www.getgrist.com/).\n")},
            "kaynak_md": (
                "# Kaynak\n\nUyarlanmış Skillpack uygulaması (`upstream_adapted`). Çalışan sembol: perform, tool/main.py.\n\n"
                f"Upstream: https://github.com/gristlabs/grist-core commit `{COMMIT}`, giriş `{ISLEVLER}/{dosya_adi}`, "
                f"sembol `{ad}`. Lisans Apache-2.0; tam metin licenses/grist-core-LICENSE.txt, bildirim "
                "licenses/grist-core-NOTICE.txt.\n\n"
                f"Pakete alınan kod (tool/main.py içinde, değiştirilmeden): {alinan}. Kaynak dosyaların tamamı kanıt olarak "
                "references/upstream/ altındadır; çalıştırılmaz.\n\n"
                "Girdi denetimi ve kanonik yazım paketin içinde taşınan, değiştirilmemiş iki açık kaynak kodla yapılır: "
                "vendor/fastjsonschema (2.22.3, BSD-3-Clause) ve vendor/rfc8785 (0.1.4, Apache-2.0); kaynakları NOTICE'ta.\n\n"
                "Doğruluk referansı: kaynak kıyası. Başarı vektörleri kaynaktaki açıklamanın (docstring) örnekleridir; "
                "references/upstream-oracle.py ile kaynak dosyadan okunur, elle yazılmaz."),
        },
        "ACIKLAMA": (f"Grist spreadsheet function {ad}({imza_metni}): {ilk}").replace("\\", "\\\\").replace('"', '\\"'),
        "GOVDE": (
            f"Grist hesap işlevi `{ad}({imza_metni})`. Kaynaktaki açıklama:\n\n```\n{belge}\n```\n\n"
            "İstek: her alan kaynaktaki argümanın adını taşır"
            + (f"; `{var}` sonraki argümanların dizisidir" if var else "")
            + (f"; {', '.join('`' + p + '`' for p in secmeli)} isteğe bağlıdır" if secmeli else "")
            + ". Yanıt: `value`, işlevin döndürdüğü değer.\n\n"
            "Davranış kaynağın kendisidir, pakette ek kural yoktur. İşlevin kendi verdiği hata `ValueError` ise yanıt "
            "INVALID_INPUT, başka bir hata ise INTERNAL_ERROR olur.\n\n"
            "Paket yalnız Python'un kendisiyle çalışır; kurulacak çalışma zamanı kitaplığı yoktur.\n\n"
            "JSON notu: JSON tam sayı ile ondalığı ayırmaz; `52.0` gibi bir sonuç yanıtta `52` olarak yazılır (değer aynıdır)."),
        "GIRDI_SEMASI": {"type": "object", "additionalProperties": False, "required": list(zorunlu),
                         "description": f"{ad}({imza_metni}) çağrısının argümanları.", "properties": ozellik},
        "SONUC_SEMASI": {"type": "object", "additionalProperties": False, "required": ["value"],
                         "properties": {"value": ARGUMAN}},
        "BOLUMLER": ["ornek"], "SINIRLAR": [], "UCLAR": [],
        "BOS_GEREKCE": {"boundaries": "kaynaktaki açıklamada sınır diye ayrılmış örnek yok; örnek uydurulmadı.",
                        "known_edge_cases": "kaynaktaki açıklamada uç durum diye ayrılmış örnek yok; örnek uydurulmadı."},
        "KAPSAM": {"ornek": "Kaynaktaki açıklamanın örnekleri."},
        "ORNEK_GECERLI": vekt[0]["id"], "ORNEK_GECERSIZ": "extra-field",
        "OGRETI": (f"İşlev kaynaktaki {ad}'dir; paket yalnız JSON isteğini argümanlara çevirir. Örnekler ve sonuçları "
                   "kaynaktaki açıklamadan alınmıştır."),
        "KAYNAK": "Paketin kendi kodu yalnız `perform`dur. Başka kural eklenmedi.",
        "ORACLE_BETIK": ORACLE_BETIK,
        "BEKLENEN_MD": "\n".join([
            "# Önceden belirlenmiş beklenen sonuçlar", "",
            f"Kaynak: gristlabs/grist-core commit `{COMMIT}`, {ISLEVLER}/{dosya_adi}, `{ad}` açıklamasındaki örnekler. "
            "Örnekler ve sonuçları kaynaktan okunmuştur; elle yazılmamıştır.", "",
            "| Vektör | Kaynaktaki çağrı | Kaynaktaki sonuç |", "|---|---|---|", tablo + aktarilmayan, "",
            "## Geçersizler", "", "Bildirilmemiş alan" + (", zorunlu argüman eksik" if zorunlu else "") + " → INVALID_INPUT.", ""]),
        "VEKTORLER": vekt,
    }


TANIM_PY = '''import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))
from grist_ortak import tanim  # noqa: E402

globals().update(tanim({dosya!r}, {ad!r}, {surum!r}))
'''


def yaz(dosya_adi, ad):
    paket = paket_adi(ad)
    hedef = HERE / "beceriler" / paket
    hedef.mkdir(parents=True, exist_ok=True)
    f = dosya(dosya_adi)
    belge = ast.get_docstring(f.ust[ad]) or ""
    (hedef / "perform.py").write_text(perform_metni(dosya_adi, ad), encoding="utf-8")
    (hedef / "sozlesme.md").write_text(
        f"# {paket}\n\nUygulamasız Linux (usta, 25 Aralık 2026). Aplikasyon: Grist (hesap tablosu), Apache-2.0. "
        f"Beceri: hesap işlevi {ad}. Tek iş.\n\nKomut, kaynakta yazdığı gibi: `{ad}({imza(dosya_adi, ad)[3]})`.\n\n"
        f"Kaynaktaki açıklama:\n\n```\n{belge}\n```\n\nKaynak: gristlabs/grist-core, commit {COMMIT}, "
        f"{ISLEVLER}/{dosya_adi} satır {f.ust[ad].lineno}.\n", encoding="utf-8")
    (hedef / "tanim.py").write_text(TANIM_PY.format(dosya=dosya_adi, ad=ad, surum=SURUM), encoding="utf-8")
    return paket


if __name__ == "__main__":
    komut, dosya_adi = sys.argv[1], sys.argv[2]
    for ad in islevler(dosya_adi):
        d, neden = durum(dosya_adi, ad)
        olan, olmayan = ornekler(dosya_adi, ad) if d != "paketlenmez" else ([], [])
        kayit = {"islev": ad, "dosya": dosya_adi, "durum": d, "neden": neden, "ornek": len(olan),
                 "aktarilamayan": [[no, k, n] for no, k, n in olmayan]}
        if komut == "yaz" and d == "paketlenir" and not (dosya_adi == "math.py" and ad == "SUM"):
            kayit["paket"] = yaz(dosya_adi, ad)
        print(json.dumps(kayit, ensure_ascii=False))
