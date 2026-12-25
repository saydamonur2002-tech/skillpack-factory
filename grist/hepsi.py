"""Örneği olan Grist hesap işlevleri için paket girdilerini üretir (paketler/<ad>/) ve dökümü yazar.

Kullanım: python hepsi.py --grist <commit çıkarımındaki sandbox/grist> --python <kaynak ortamının python'u> [--karsilastir]

Adımlar (paket kodu çalıştırılmaz):
1. Kaynak dosyalar ast ile çözümlenir: her işlevin gerek duyduğu üst düzey tanımlar ve içe aktarmalar bulunur.
   Standart kitaplık dışı bir ad gereken işlev nedeniyle birlikte paketlenemeyenler listesine yazılır.
2. Girdi örnekleri yalnız kaynak dosyadaki belge örneklerinden alınır (işlevin sabit argümanlı çağrıları).
3. Beklenen değerler commit'teki gerçek sembolün ayrı süreçteki doğrudan çağrısından alınır (§7.1).
4. Şemalar örneklerde görülen türlerden türetilir; şablon dosyalar yazılır.
--karsilastir: hiçbir şey yazmaz; yeniden üretilen dosyaları var olanlarla karşılaştırır.
"""
import argparse
import ast
import doctest
import hashlib
import json
import subprocess
import sys
from pathlib import Path

BURASI = Path(__file__).resolve().parent
sys.path[:0] = [str(BURASI / "bagimlilik/rfc8785-0.1.4-py3-none-any.whl")]
import rfc8785  # noqa: E402

SURUM = "1.0.0"  # üretilen paketlerin sürümü
ELLE = {"SUM"}  # elle yazılan paket (grist-sum); bu betik dokunmaz
ONEK = "sandbox/grist/functions/"
DOSYALAR = ["date", "info", "logical", "lookup", "math", "prevnext", "schedule", "stats", "text"]
YASAK = {"random": "rastgele", "uuid": "rastgele", "os": "ortam", "time": "saat", "socket": "ağ", "urllib": "ağ",
         "subprocess": "dış süreç", "locale": "yerel ayar"}
SAAT = {"now", "today", "utcnow", "localtime"}
SABIT = json.loads((BURASI / "kaynak.json").read_text())["grist-core"]
ILETI = "Girdi koşulları karşılanmadı."
TUR_ADI = {"number": "sayi", "string": "metin", "boolean": "mantik", "null": "bos", "array": "dizi", "object": "nesne"}
TUR_TR = {"number": "sayı", "string": "metin", "boolean": "mantıksal değer", "null": "null", "array": "dizi", "object": "nesne"}


class Paketlenemez(Exception):
    pass


def oku(dosya):
    return (BURASI / "kaynak/grist-core" / ONEK / f"{dosya}.py").read_bytes()


AGAC = {d: ast.parse(oku(d)) for d in DOSYALAR + ["unimplemented"]}


def ust_duzey(dosya):
    """ad -> ('def'|'class'|'assign', düğüm) ya da ('import', modül, öznitelik, düzey)."""
    adlar = {}
    for d in AGAC[dosya].body:
        if isinstance(d, (ast.FunctionDef, ast.ClassDef)):
            adlar[d.name] = ("def", d)
        elif isinstance(d, ast.Assign):
            for h in d.targets:
                if isinstance(h, ast.Name):
                    adlar[h.id] = ("assign", d)
        elif isinstance(d, ast.Import):
            for n in d.names:
                adlar[n.asname or n.name.split(".")[0]] = ("import", n.name, None, 0)
        elif isinstance(d, ast.ImportFrom) and d.module != "__future__":
            for n in d.names:
                adlar[n.asname or n.name] = ("import", d.module or "", n.name, d.level)
    return adlar


UST = {d: ust_duzey(d) for d in AGAC}


def kapanis(dosya, ad, sonuc, sira):
    """İşlevin gerek duyduğu adları dosya dosya toplar. sonuc: dosya -> ad kümesi; sira: bağımlılık önce."""
    if ad in sonuc.setdefault(dosya, set()):
        return
    kayit = UST[dosya][ad]
    if kayit[0] == "import":
        _, modul, oznitelik, duzey = kayit
        kok = modul.split(".")[0]
        if duzey or kok == "functions":  # depodaki başka işlev dosyası
            hedef = modul.split(".")[-1]
            if oznitelik is None or hedef not in UST or oznitelik not in UST[hedef]:
                raise Paketlenemez(f"Grist nesnesi: modül nesnesi {modul or '.'}.{oznitelik}")
            kapanis(hedef, oznitelik, sonuc, sira)
            return
        if kok in YASAK:
            raise Paketlenemez(f"{YASAK[kok]}: {kok}")
        if kok not in sys.stdlib_module_names:
            grist = (Path(ARG.grist) / f"{kok}.py").exists()
            raise Paketlenemez(f"{'Grist nesnesi' if grist else 'başka kitaplık'}: {modul}{'.' + oznitelik if oznitelik else ''}")
        sonuc[dosya].add(ad)
        return
    sonuc[dosya].add(ad)
    for dugum in ast.walk(kayit[1]):
        if isinstance(dugum, ast.Name) and dugum.id in UST[dosya] and dugum.id != ad:
            kapanis(dosya, dugum.id, sonuc, sira)
        if isinstance(dugum, ast.Attribute) and dugum.attr in SAAT:
            raise Paketlenemez(f"saat: .{dugum.attr}")
    if dosya not in sira:
        sira.append(dosya)


def json_mu(deger):
    if deger is None or type(deger) in (bool, str):
        return True
    if type(deger) is int:
        return abs(deger) <= 2 ** 53 - 1
    if type(deger) is float:
        return deger == deger and abs(deger) != float("inf")
    if type(deger) is list:
        return all(json_mu(o) for o in deger)
    if type(deger) is dict:
        return all(type(k) is str and json_mu(v) for k, v in deger.items())
    return False


def tur(deger):
    return ("null" if deger is None else "boolean" if type(deger) is bool else "number" if type(deger) in (int, float)
            else "string" if type(deger) is str else "array" if type(deger) is list else "object")


def sema(degerler):
    """Görülen değerlerin türlerinden şema."""
    turler = sorted({tur(d) for d in degerler})
    s = {"type": turler[0] if len(turler) == 1 else turler}
    ogeler = [o for d in degerler if type(d) is list for o in d]
    if "array" in turler:
        s["items"] = sema(ogeler) if ogeler else False
    return s


def ornekler(dugum, imza):
    """Belge örneklerindeki sabit argümanlı çağrılar -> girdi nesneleri (kaynaktaki sırayla, yinelenmeden)."""
    adlar, degisken = imza
    bulunan, atlanan = [], 0
    for ornek in doctest.DocTestParser().get_examples(ast.get_docstring(dugum) or ""):
        try:
            agac = ast.parse(ornek.source)
        except SyntaxError:
            continue
        for c in ast.walk(agac):
            if not (isinstance(c, ast.Call) and isinstance(c.func, ast.Name) and c.func.id == dugum.name):
                continue
            try:
                konum = [ast.literal_eval(x) for x in c.args]
                adli = {k.arg: ast.literal_eval(k.value) for k in c.keywords}
            except (ValueError, TypeError, SyntaxError):
                atlanan += 1
                continue
            girdi = dict(zip(adlar, konum))
            fazla = konum[len(adlar):]
            if (fazla and not degisken) or None in adli or set(adli) - set(adlar) or set(adli) & set(girdi) \
                    or (degisken and len(girdi) < len(adlar)):
                atlanan += 1
                continue
            girdi.update(adli)
            if fazla:
                girdi[degisken] = fazla
            if not json_mu(girdi):
                atlanan += 1
            elif girdi not in bulunan:
                bulunan.append(girdi)
    return bulunan, atlanan


COCUK = """
import importlib, json, sys
sys.path.insert(0, ".")
TURLER = (bool, int, float, str, type(None), list, dict)
def duz(v):
    if type(v) not in TURLER or (type(v) is float and (v != v or abs(v) == float("inf"))):
        return False
    if type(v) is list:
        return all(duz(o) for o in v)
    if type(v) is dict:
        return all(type(k) is str and duz(o) for k, o in v.items())
    return True
for c in json.load(sys.stdin):
    islev = getattr(importlib.import_module(c["module"]), c["symbol"])
    g = c["input"]
    try:
        d = islev(**g) if c["vararg"] is None else islev(*(g[a] for a in c["before"]), *g.get(c["vararg"], ()))
    except Exception as hata:
        print(json.dumps({"raises": type(hata).__name__}))
        continue
    print(json.dumps({"type": type(d).__name__, "repr": repr(d)[:200], **({"value": d} if duz(d) else {})}))
"""


def cozumle():
    """Bütün açık işlevler -> (paketlenecek tanımlar, dışarıda kalanlar)."""
    adaylar, disarida = [], []
    for dosya in DOSYALAR:
        for d in AGAC[dosya].body:
            if not (isinstance(d, ast.FunctionDef) and d.name.replace("_", "").isupper() and not d.name.startswith("_")):
                continue
            if d.name in ELLE:
                continue
            kayit = {"symbol": d.name, "file": dosya}
            if any(getattr(x, "id", "") == "unimplemented" for x in d.decorator_list):
                disarida.append({**kayit, "durum": "paketlenemez", "neden": "gövdesi yok (@unimplemented)"})
                continue
            if ">>>" not in (ast.get_docstring(d) or ""):
                disarida.append({**kayit, "durum": "orneksiz", "neden": "kaynakta örnek yok"})
                continue
            a = d.args
            try:
                if a.kwarg or a.kwonlyargs or a.posonlyargs:
                    raise Paketlenemez("imza: anahtar sözcük argümanları")
                tanimlar, sira = {}, []
                kapanis(dosya, d.name, tanimlar, sira)
            except Paketlenemez as p:
                disarida.append({**kayit, "durum": "paketlenemez", "neden": str(p)})
                continue
            adlar = [x.arg for x in a.args]
            zorunlu = adlar[:len(adlar) - len(a.defaults)] if not a.vararg else adlar
            girdiler, atlanan = ornekler(d, (adlar, a.vararg.arg if a.vararg else None))
            adaylar.append({**kayit, "params": adlar, "required": zorunlu, "vararg": a.vararg.arg if a.vararg else None,
                            "defs": [[f, sorted(tanimlar[f])] for f in sira if tanimlar[f]], "inputs": girdiler,
                            "skipped": atlanan, "line": d.lineno, "doc": ast.get_docstring(d)})
    return adaylar, disarida


def oracle(adaylar):
    cagrilar = [{"module": f"functions.{a['file']}", "symbol": a["symbol"], "before": a["params"], "vararg": a["vararg"],
                 "input": json.loads(rfc8785.dumps(g))} for a in adaylar for g in a["inputs"]]
    cikti = subprocess.run([ARG.python, "-I", "-c", COCUK], cwd=ARG.grist, check=True, input=json.dumps(cagrilar),
                           capture_output=True, text=True).stdout.splitlines()
    assert len(cikti) == len(cagrilar)
    donen = iter(json.loads(s) for s in cikti)
    for a in adaylar:
        a["returns"] = [next(donen) for _ in a["inputs"]]


def bolum_kimligi(a, girdi):
    parcalar = [TUR_ADI[tur(girdi[p])] if p in girdi else "yok" for p in a["params"] + ([a["vararg"]] if a["vararg"] else [])]
    kimlik = "tur-" + ("-".join(parcalar) if parcalar else "argumansiz")
    return kimlik if len(kimlik) <= 64 else "tur-" + hashlib.sha256(kimlik.encode()).hexdigest()[:16]


def yanlis_tur(s):
    for aday in ({}, "x", 1, True, None, []):
        izinli = s["type"] if isinstance(s["type"], list) else [s["type"]]
        if tur(aday) not in izinli:
            return aday
    return None


def paket(a):
    """Bir işlevin paket dosyaları: yol -> bayt. Başarı örneği yoksa Paketlenemez."""
    ad = "grist-" + a["symbol"].lower().replace("_", "-")
    giris = ONEK + a["file"] + ".py"
    ref = f"{SABIT['repository']} commit {SABIT['commit']} {giris} {a['symbol']}"
    ozetler = SABIT["files"]
    vektorler, kullanilan = [], []
    for girdi, d in zip(a["inputs"], a["returns"]):
        girdi = json.loads(rfc8785.dumps(girdi))
        if "raises" in d:
            kayit = ("invalid", [], {"ok": False, "error": {"code": "INVALID_INPUT", "message": ILETI}}, 2,
                     {"kind": "upstream", "reference": f"{ref} ({d['raises']} yükseltir)", "sha256": ozetler[giris]})
        elif "value" not in d:
            continue  # sonuç JSON değeri değil; örnek kullanılmaz
        else:
            try:
                rfc8785.dumps(d["value"])
            except ValueError:
                continue
            kayit = ("typical", [bolum_kimligi(a, girdi)], {"ok": True, "result": d["value"]}, 0,
                     {"kind": "upstream", "reference": ref, "sha256": ozetler[giris]})
        kullanilan.append((girdi, d))
        vektorler.append({"id": f"ornek-{len(vektorler) + 1}", "case": kayit[0], "covers": kayit[1], "input": girdi,
                          "expected": kayit[2], "expected_exit": kayit[3], "oracle": kayit[4]})
    basari = [v for v in vektorler if v["expected_exit"] == 0]
    if not basari:
        neden = sorted({d.get("type", d.get("raises")) for d in a["returns"]})
        raise Paketlenemez("JSON'a taşınabilir örnek yok" + (f" (dönen tür: {', '.join(neden)})" if neden else
                                                             " (argümanlar sabit JSON değeri değil)"))

    tumu = a["params"] + ([a["vararg"]] if a["vararg"] else [])
    ozellik = {}
    for p in tumu:
        degerler = [g[p] for g, _ in kullanilan if p in g]
        if p == a["vararg"]:
            ozellik[p] = {"type": "array", "items": sema([o for d in degerler for o in d])}
        elif degerler:
            ozellik[p] = sema(degerler)
    for p, s in ozellik.items():
        s["description"] = (f"{a['symbol']} işlevinin {'kalan argümanları' if p == a['vararg'] else p + ' argümanı'}. "
                            "Kabul edilen türler kaynak örneklerinde görülen türlerdir. Birimsizdir; yuvarlama, varsayılan değer "
                            "ve sayı duyarlığı kaynak işlevinkidir; sayılar ikili64 olarak okunur.")
    zorunlu = [p for p in a["required"] if p in ozellik]
    girdi_sema = {"$schema": "https://json-schema.org/draft/2020-12/schema", "type": "object", "additionalProperties": False,
                  "required": zorunlu, "properties": ozellik}
    sonuc_sema = sema([v["expected"]["result"] for v in basari])
    sonuc_sema["description"] = f"{a['symbol']} işlevinin döndürdüğü değer."
    cikti_sema = json.loads((BURASI / "paketler/grist-sum/schema/output.schema.json").read_text())
    cikti_sema["oneOf"][0]["properties"]["result"] = sonuc_sema

    sozlesme = {"kind": "contract", "reference": "SKILLPACK_STANDARDI v3.0.0 §5.2 INVALID_INPUT; schema/input.schema.json",
                "sha256": hashlib.sha256(rfc8785.dumps(girdi_sema) + b"\n").hexdigest()}
    ilk = basari[0]["input"]
    gecersizler = [("gecersiz-fazla-alan", {**ilk, "ek_alan": 1})]
    if zorunlu:
        gecersizler.append(("gecersiz-eksik-alan", {k: v for k, v in ilk.items() if k != zorunlu[0]}))
    for p in tumu:
        if p in ilk and yanlis_tur(ozellik[p]) is not None or p in ilk and yanlis_tur(ozellik[p]) is None and False:
            gecersizler.append(("gecersiz-yanlis-tur", {**ilk, p: yanlis_tur(ozellik[p])}))
            break
    for kimlik, girdi in gecersizler:
        vektorler.append({"id": kimlik, "case": "invalid", "covers": [], "input": girdi, "expected_exit": 2,
                          "expected": {"ok": False, "error": {"code": "INVALID_INPUT", "message": ILETI}}, "oracle": sozlesme})

    bolumler = {}
    for v in basari:
        bolumler.setdefault(v["covers"][0], v)
    kaynak_dosyalar = sorted({f for f, _ in a["defs"]})
    kod_yollari = [f"references/upstream/{ONEK}{f}.py" for f in kaynak_dosyalar]
    kunye = json.loads((BURASI / "paketler/grist-sum/manifest.json").read_text())
    kunye.update(name=ad, version=SURUM, input_partitions=sorted(bolumler), boundaries=[], known_edge_cases=[])
    kunye["limits"]["output_bytes"] = 65536
    kunye["source"].update(entry_path=giris, symbol=a["symbol"], files=[
        {"upstream_path": "LICENSE.txt", "package_path": "licenses/grist-core-LICENSE.txt", "role": "license", "sha256": ozetler["LICENSE.txt"]},
        {"upstream_path": "NOTICE.txt", "package_path": "licenses/grist-core-NOTICE.txt", "role": "notice", "sha256": ozetler["NOTICE.txt"]},
        *({"upstream_path": f"{ONEK}{f}.py", "package_path": f"references/upstream/{ONEK}{f}.py", "role": "code",
           "sha256": ozetler[f"{ONEK}{f}.py"]} for f in kaynak_dosyalar)])
    next(c for c in kunye["license"]["components"] if c["id"] == "grist-core")["paths"] = kod_yollari

    def yaz_tur(s):
        t = s["type"] if isinstance(s["type"], list) else [s["type"]]
        return ", ".join(TUR_TR[x] for x in t)

    def satir(v):
        return rfc8785.dumps(v).decode()

    ozet_cumle = " ".join((a["doc"] or "").split("\n\n")[0].split())
    tanim_tablosu = "\n".join(f"| `{ONEK}{f}.py` | `references/upstream/{ONEK}{f}.py` | {', '.join(f'`{n}`' for n in adlar)} |"
                              for f, adlar in a["defs"])
    ornek_girdi = satir(basari[0]["input"])
    ornek_cikti = rfc8785.dumps(basari[0]["expected"]).decode()
    hata_cikti = rfc8785.dumps(vektorler[-len(gecersizler)]["expected"]).decode()
    yukselten = [v["id"] for v in vektorler if v["expected_exit"] == 2 and v["oracle"]["kind"] == "upstream"]
    aciklama = (f"Grist {a['symbol']} hesap işlevini çağırır ve döndürdüğü değeri verir. Kaynak açıklaması: {ozet_cumle} "
                f"Bir değer için Grist {a['symbol']} sonucu gerektiğinde seçilir.")[:1000]
    dosyalar = {}
    dosyalar["SKILL.md"] = f"""---
name: {ad}
description: {json.dumps(aciklama, ensure_ascii=False)}
---

# {ad}

## Görev

Grist hesap işlevi `{a['symbol']}` çağrılır ve döndürdüğü değer verilir. Paket yalnız bu işi yapar; başka işlev, kip ya da komut yoktur.

Kaynak dosyadaki açıklama (İngilizce, değiştirilmeden): {ozet_cumle}

## İşlev

1. `tool/main.py` stdin'den tek JSON nesnesini okur. Tek giriş noktası budur.
2. Girdi [schema/input.schema.json](schema/input.schema.json) ile denetlenir. Denetimi fastjsonschema 2.22.3 yapar.
3. `{a['symbol']}` çağrılır. {'Girdi alanları işlevin aynı adlı argümanlarıdır.' if not a['vararg'] else f"Alanlar işlevin argümanlarıdır; `{a['vararg']}` dizisinin öğeleri sırayla kalan argümanlar olur."}
   Çalışan kod, Grist deposundan değiştirilmeden alınan dosyalardaki tanımlardır ([SOURCE.md](SOURCE.md)). Pakette başka hesap kodu yoktur.
4. Yanıt [schema/output.schema.json](schema/output.schema.json) biçiminde, RFC 8785 ile stdout'a yazılır. Yazımı rfc8785 0.1.4 yapar.

| Alan | Zorunlu | Kabul edilen türler |
| --- | --- | --- |
{chr(10).join(f"| `{p}` | {'evet' if p in zorunlu else 'hayır'} | {yaz_tur(s)} |" for p, s in ozellik.items()) or '| — | — | Girdi boş nesnedir. |'}

Sonuç `result` alanındadır; türü: {yaz_tur(sonuc_sema)}.

## Sınırlar

- Girdi en çok 65.536 bayttır. Tabloda olmayan alan ve tür kabul edilmez.
- Yanıt en çok 65.536 bayttır; daha uzun yanıt üreten çağrı Skill Runner tarafından `RESOURCE_LIMIT` ile kesilir.
- Kabul edilen türler, kaynak dosyadaki örneklerde görülen türlerle sınırlıdır; işlevin başka türlerle davranışı bu paketin kapsamında değildir.
- Girdideki sayılar sonlu olmalı, tamsayıların mutlak değeri 2^53−1'i aşmamalıdır. Sonuç bu aralığın dışındaysa ya da işlev girdiyi
  reddedip hata yükseltirse yanıt `INVALID_INPUT` olur.
- Değerler birimsizdir. Yuvarlama ve duyarlık kaynak işlevinkidir; paket ayrıca yuvarlama yapmaz. Yazımda `52.0` ile `52` aynı sayıdır.
- Varsayılan değerler kaynak işlevin kendi varsayılanlarıdır. Saat dilimi, yerel ayar, ağ, dosya ve ortam değişkeni kullanılmaz.
- Kaynak dosyalar modül olarak içe aktarılmaz; yalnız [SOURCE.md](SOURCE.md) içinde adı geçen tanımlar yürütülür.

## Önkoşullar

Linux ve Python 3.12. Çalışma ortamında fastjsonschema 2.22.3 ve rfc8785 0.1.4 kurulu olmalıdır. Bu iki kitaplık paketin
içinde değildir; künyede sürüm ve SHA-256 ile bildirilir ve ortam, bunlar için ayrılmış çevrimdışı depodan ağsız kurulur.
Kurulu değilse paket çalışmaz. Ağ kullanılmaz.

## Girdi sınıfları, sınırlar ve uç durumlar

| Kimlik | Tür | Anlam ve giriş kuralı |
| --- | --- | --- |
{chr(10).join(f"| `{k}` | girdi sınıfı | Argüman türleri bu örnekteki gibidir: `{satir(v['input'])}` (`{v['id']}`). |" for k, v in sorted(bolumler.items()))}

Sınır listesi (`boundaries`) boştur: kaynak dosya bu işlev için sınır ilan etmez; çağrı sözleşmesinin sınırları yukarıda yazılıdır.
Uç durum listesi (`known_edge_cases`) boştur: kaynaktaki bütün örnekler girdi sınıfı olarak kapsanır.

## Hata davranışı

Yanıt stdout'a tek satır JSON olarak yazılır; çıkış kodu yanıtla birlikte okunur.

| Çıkış kodu | `error.code` | Koşul |
| --- | --- | --- |
| 0 | — | Başarı: `{{"ok":true,"result":…}}` |
| 2 | `INPUT_TOO_LARGE` | Girdi 65.536 baytı aştı. |
| 2 | `INVALID_JSON` | Girdi geçerli UTF-8 JSON değil, BOM ya da yinelenen anahtar var, ya da bir sayı desteklenen aralıkta değil. |
| 2 | `INVALID_INPUT` | Girdi şemaya uymuyor, işlev girdiyi reddetti ya da sonuç yazılabilir aralıkta değil. |
| 3 | `INTERNAL_ERROR` | İşlev tamamlanamadı. |

## Örnekler

Paket kökünden çalıştırılır. Girdi stdin'e verilir, çıkış kodu `$?` ile okunur.

Geçerli çağrı (`tests/vectors.json` içindeki `{basari[0]['id']}`):

```sh
python3.12 -B tool/main.py <<'GIRDI'; echo "cikis=$?"
{ornek_girdi}
GIRDI
```

```text
{ornek_cikti}
cikis=0
```

Geçersiz çağrı (`tests/vectors.json` içindeki `gecersiz-fazla-alan`, tanımsız alan):

```sh
python3.12 -B tool/main.py <<'GIRDI'; echo "cikis=$?"
{satir(gecersizler[0][1])}
GIRDI
```

```text
{hata_cikti}
cikis=2
```

## Doğruluk düzeyi

`sozlesme`: beklenen değerler kaynak deposundaki `{a['symbol']}` işlevinin doğrudan çağrısından alınmıştır. Bağımsız kıyas yoktur;
bu yüzden hiçbir sınıf bağımsız kıyasla kapsanmaz. Ayrıntı [SOURCE.md](SOURCE.md) ve [TEACHING.md](TEACHING.md) içindedir.
""".encode()
    cagri = ("islev(**girdi)" if not a["vararg"] else
             f"islev(*(girdi[a] for a in {a['params']!r}), *girdi.get({a['vararg']!r}, ()))")
    dosyalar["SOURCE.md"] = f"""# {ad} kaynak kaydı

## Çalışan sembol

| Alan | Değer |
| --- | --- |
| Depo | {SABIT['repository']} |
| Commit | `{SABIT['commit']}` |
| Dosya | `{giris}` (satır {a['line']}) |
| Sembol | `{a['symbol']}` |
| Paketteki giriş | `tool/main.py` içindeki `run` |

## Kaynak eşlemesi

| Kaynak yolu | Paket yolu | Yürütülen tanımlar |
| --- | --- | --- |
{tanim_tablosu}
| `LICENSE.txt` | `licenses/grist-core-LICENSE.txt` | — |
| `NOTICE.txt` | `licenses/grist-core-NOTICE.txt` | — |

## Değişiklikler ve kapsam

Kaynak dosyalar değiştirilmemiştir; baytları commit'teki baytlarla aynıdır ve çalışan kod bu dosyalardan okunur.

`tool/main.py` dosyaları modül olarak içe aktarmaz. Her dosyayı ayrıştırır ve yalnız yukarıdaki tabloda adı geçen üst düzey
tanımları (işlev, sabit, standart kitaplık içe aktarması) dosyadaki sırayla, ortak bir ad alanında yürütür. Dosyaların öteki
satırları yürütülmez. Bunun nedeni: bu dosyalar modül olarak yüklendiğinde Grist veri motorunun modüllerini ve `{a['symbol']}`
işlevinin kullanmadığı kitaplıkları ister. Tablodaki adlar, işlevin gövdesinden başlayarak kullanılan adların izlenmesiyle
bulunmuştur; hepsi kaynak dosyalarda ya da Python standart kitaplığında tanımlıdır.

Aynı dosyalardaki öteki işlevler bu paketin kapsamında değildir.

## Girdi ve çıktı eşlemesi

- Çağrı: `{cagri}`; `girdi` stdin'deki JSON nesnesidir.
- JSON sayısı Python `int` ya da `float` olur; `true`/`false` `bool`, `null` `None`, metin `str`, dizi `list`, nesne `dict` olur.
- Dönen değer RFC 8785 ile yazılır. Bu yazım `int` ile aynı değerdeki `float` arasında ayrım taşımaz.
- İşlev hata yükseltirse ya da dönen değer RFC 8785 ile yazılamıyorsa yanıt `INVALID_INPUT` olur.

## Referans davranış

`tests/vectors.json` içindeki `upstream` vektörlerinin girdileri kaynak dosyadaki `{a['symbol']}` belge örneklerinde geçen
çağrılardır; beklenen değerleri yukarıdaki commit'te gerçek `functions.{a['file']}.{a['symbol']}` sembolünün ayrı bir süreçte
doğrudan çağrısından alınmıştır. `contract` vektörleri kaynaktan gelmez; çağrı sözleşmesine ve girdi şemasına dayanır.
Yeniden çalıştırma:

```sh
git init g && cd g
git fetch --depth 1 {SABIT['repository']} {SABIT['commit']}
git checkout FETCH_HEAD
python3.12 -m venv v && v/bin/pip install --no-deps -r sandbox/requirements.txt
cd sandbox/grist
../../v/bin/python -I - <<'KOD'
import json, sys
sys.path.insert(0, ".")
from functions.{a['file']} import {a['symbol']} as islev
girdi = json.loads({ornek_girdi!r})
print(repr({cagri}))
KOD
```

`girdi` satırındaki değer vektörün `input` alanıdır (burada `{basari[0]['id']}`).

## Üçüncü taraf bileşenler

Pakette Grist dosyaları dışında üçüncü taraf kod yoktur. Çalışma zamanı bağımlılıkları pakete katılmaz; ortamdan gelir:

| Bileşen | Sürüm | Dağıtım ve SHA-256 | Kaynak commit'i |
| --- | --- | --- | --- |
| fastjsonschema | 2.22.3 | `fastjsonschema-2.22.3-py3-none-any.whl` `f670b443830b75aca3f00b75949efa20f4b2a80302ec7a21505c28dd54cffd43` | https://github.com/horejsek/python-fastjsonschema `9d3f5ee74d0749ef4abf695f370437aca5f9d56c` (etiket `v2.22.3`) |
| rfc8785 | 0.1.4 | `rfc8785-0.1.4-py3-none-any.whl` `520d690b448ecf0703691c76e1a34a24ddcd4fc5bc41d589cb7c58ec651bcd48` | https://github.com/trailofbits/rfc8785.py `4d9b161f6054301d98d0566e813d020fb019ee10` (etiket `v0.1.4`) |

Dağıtımlar PyPI'da yayımlanan arşivlerdir. İçlerindeki Python dosyaları yukarıdaki commit'lerdeki dosyalarla bayt bayt
aynıdır (`fastjsonschema/`, `src/rfc8785/`). fastjsonschema girdi şemasını, rfc8785 yanıtın yazımını yapar.
fastjsonschema şemayı Draft 2019-09 üreticisiyle derler; girdi şeması yalnız Draft 2020-12 ile aynı anlamı taşıyan
anahtarları kullanır (`type`, `required`, `properties`, `additionalProperties`, `items`).
""".encode()
    dosyalar["TEACHING.md"] = f"""# {ad} öğretim kaydı

Kural sürümü: {SURUM}

## Uygulanan kurallar

| Kural | Açıklama | Vektör |
| --- | --- | --- |
| K1 | Sonuç, kaynak `{a['symbol']}` işlevinin aynı argümanlarla döndürdüğü değerdir. | {', '.join(f"`{v['id']}`" for v in basari)} |
| K2 | İşlevin reddettiği girdi `INVALID_INPUT` alır. | {', '.join(f"`{k}`" for k in yukselten) or 'kaynakta örneği yok'} |
| K3 | Yalnız girdi şemasındaki alanlar ve türler kabul edilir. | {', '.join(f"`{k}`" for k, _ in gecersizler)} |

## Sınırlar

- K1 ve K2 kaynak işlevin davranışıdır; `ornek-…` girdileri kaynak dosyadaki örneklerdir.
- K3 çağrı sözleşmesinden gelir; `gecersiz-…` girdileri kaynaktan gelmez, girdi şemasından türetilmiştir.
- Kabul edilen türler kaynak örneklerinde görülenlerle sınırlıdır.
""".encode()
    dosyalar["LICENSE"] = (BURASI / "paketler/grist-sum/LICENSE").read_bytes()
    dosyalar["NOTICE"] = (BURASI / "paketler/grist-sum/NOTICE").read_text().replace("grist-sum", ad, 1).replace(
        "   Files: references/upstream/sandbox/grist/functions/math.py\n          references/upstream/sandbox/grist/functions/info.py\n",
        "   Files: " + "\n          ".join(kod_yollari) + "\n").encode()
    assert all(y.encode() in dosyalar["NOTICE"] for y in kod_yollari)
    sablon = (BURASI / "sablon/main.py").read_text()
    dosyalar["tool/main.py"] = (sablon.replace("@AD@", ad).replace("@SEMBOL@", a["symbol"])
                                .replace("@TANIMLAR@", repr(tuple((f + ".py", tuple(n)) for f, n in a["defs"])))
                                .replace("@ONCEKI@", repr(tuple(a["params"]))).replace("@DEGISKEN@", repr(a["vararg"]))).encode()
    dosyalar["tests/test_contract.py"] = (BURASI / "sablon/test_contract.py").read_bytes()
    dosyalar["tests/vectors.json"] = rfc8785.dumps(vektorler) + b"\n"
    dosyalar["schema/input.schema.json"] = json.dumps(girdi_sema, indent=2, ensure_ascii=False).encode() + b"\n"
    dosyalar["schema/output.schema.json"] = json.dumps(cikti_sema, indent=2, ensure_ascii=False).encode() + b"\n"
    dosyalar["manifest.json"] = json.dumps(kunye, indent=2, ensure_ascii=False).encode() + b"\n"
    dosyalar["paket.json"] = b'{"wheel_texts": {}}\n'
    return ad, dosyalar, len(vektorler)


p = argparse.ArgumentParser()
p.add_argument("--grist", required=True)
p.add_argument("--python", required=True)
p.add_argument("--karsilastir", action="store_true")
ARG = p.parse_args()

for yol, beklenen in SABIT["files"].items():  # çözümlenen baytlar sabit özetlerle aynı; kaynak ortamı da aynı commit
    assert hashlib.sha256((BURASI / "kaynak/grist-core" / yol).read_bytes()).hexdigest() == beklenen
    if yol.startswith("sandbox/grist/"):
        assert (Path(ARG.grist).parent.parent / yol).read_bytes() == (BURASI / "kaynak/grist-core" / yol).read_bytes()

adaylar, dokum = cozumle()
oracle(adaylar)
farkli = 0
for a in adaylar:
    try:
        ad, dosyalar, sayi = paket(a)
    except Paketlenemez as neden:
        dokum.append({"symbol": a["symbol"], "file": a["file"], "durum": "paketlenemez", "neden": str(neden)})
        continue
    dokum.append({"symbol": a["symbol"], "file": a["file"], "durum": "paket", "ad": ad, "surum": SURUM, "vektor": sayi,
                  "atlanan_ornek": a["skipped"] + sum("value" not in d and "raises" not in d for d in a["returns"])})
    for yol, veri in dosyalar.items():
        hedef = BURASI / "paketler" / ad / yol
        if ARG.karsilastir:
            farkli += not hedef.exists() or hedef.read_bytes() != veri
        else:
            hedef.parent.mkdir(parents=True, exist_ok=True)
            hedef.write_bytes(veri)
dokum.sort(key=lambda k: (k["file"], k["symbol"]))
metin = "".join(json.dumps(k, ensure_ascii=False, sort_keys=True) + "\n" for k in dokum)
if ARG.karsilastir:
    farkli += (BURASI / "dokum.jsonl").read_text() != metin
    print("KIYAS:", "ayni" if not farkli else f"FARKLI ({farkli})")
    sys.exit(1 if farkli else 0)
(BURASI / "dokum.jsonl").write_text(metin)
sayim = {}
for k in dokum:
    sayim[k["durum"]] = sayim.get(k["durum"], 0) + 1
print(json.dumps(sayim, ensure_ascii=False))
