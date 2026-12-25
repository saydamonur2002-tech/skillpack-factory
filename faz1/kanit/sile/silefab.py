"""Yazım aracı (kanıt; fabrikanın parçası değildir): Lua kaynaklı SILE becerileri. jsfab.py'nin Lua uyarlaması.

uygulama_kur(u): SILE'ın seçilen Lua dosyalarını (değişmeden) ve derlenmiş modülleri bağımlılık tekerleğine koyar, kurar.
beceri_yaz(u, b): kıyası (ayrı süreç, LuaJIT 2.1, commit çıkarımındaki dosyalar) çalıştırır; perform.py, sozlesme.md, tanim yazar.
"""
import ast, hashlib, json, shutil, subprocess
from pathlib import Path
DEPO = Path("/home/user/skillpack-factory")
FAB = DEPO / "chain/fabrika"
BAG = DEPO / "faz1/bagimlilik"
CALISMA = Path("/tmp/claude-0/s/829310560760/scratchpad/f1")
YAPIM = CALISMA / "sile-yapim"
PY = "/home/py312/bin/python"
LUPA = "lupa-2.9-cp312-cp312-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl"
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()


def kos(*a, **k):
    r = subprocess.run(a, capture_output=True, text=True, **k)
    assert r.returncode == 0, (a[:3], r.stdout[-800:], r.stderr[-1500:])
    return r.stdout


def uygulama_kur(u):
    """u: kisa, repo, commit, kaynak, spdx, hak, lisans_dosyasi, lua [kaynak yolları], moduller {ad.so: açıklama}, surum,
    sandiklar [(ad, sürüm, lisans ifadesi)], ek_lisans [(başlık, dosya yolu)], yapim_md."""
    paket, dizin = "sile_lua", BAG / "sile-lua"
    if (dizin / paket).exists(): shutil.rmtree(dizin / paket)
    (dizin / paket / "modul").mkdir(parents=True); (dizin / "yapim").mkdir(exist_ok=True)
    for yol in u["lua"]:
        hedef = dizin / paket / "kaynak" / yol; hedef.parent.mkdir(parents=True, exist_ok=True)
        hedef.write_bytes(subprocess.run(["git", "-C", str(u["kaynak"]), "show", f"{u['commit']}:{yol}"], capture_output=True, check=True).stdout)
    for ad in u["moduller"]:
        shutil.copyfile(YAPIM / "so" / ad, dizin / paket / "modul" / ad)
    metin = [f"===== {u['kisa']} ({u['repo']} commit {u['commit']}; {u['spdx']}) =====\n" + (Path(u["kaynak"]) / u["lisans_dosyasi"]).read_text(encoding="utf-8")]
    for baslik, yol in u["ek_lisans"]:
        metin.append(f"===== {baslik} =====\n" + Path(yol).read_text(encoding="utf-8", errors="replace") + "\n")
    kayit = sorted(Path("/root/.cargo/registry/src").glob("*"))[0]
    for ad, surum, ifade in u["sandiklar"]:
        d = kayit / f"{ad}-{surum}"
        ld = sorted(f for f in d.iterdir() if f.name.upper().startswith(("LICENSE-MIT", "LICENSE.MIT", "LICENSE", "COPYING")))
        mit = [f for f in ld if "MIT" in f.name.upper()] or ld
        metin.append(f"===== Rust sandığı {ad} {surum} ({ifade}; rusile.so içine statik bağlı) =====\n"
                     + (mit[0].read_text(encoding="utf-8", errors="replace") if mit else "(sandıkta lisans dosyası yok)") + "\n")
    (dizin / paket / "LICENSES.txt").write_text("\n".join(metin), encoding="utf-8")
    (dizin / "yapim" / "YAPIM.md").write_text(u["yapim_md"], encoding="utf-8")
    (dizin / "yapim" / "kaynak-dosyalari.txt").write_text(
        "".join(f"{sha(dizin / paket / 'kaynak' / y)}  {y}\n" for y in u["lua"])
        + "".join(f"{sha(dizin / paket / 'modul' / m)}  modul/{m}  ({a})\n" for m, a in u["moduller"].items()), encoding="utf-8")
    (dizin / "pyproject.toml").write_text(f'''[build-system]
requires = ["setuptools==80.9.0"]
build-backend = "setuptools.build_meta"

[project]
name = "sile-lua"
version = "{u['surum']}"
description = "{u['repo']} commit {u['commit']}: seçilen Lua dosyaları (değişmeden) ve Lua 5.4 için derlenmiş modüller (linux x86_64)"
requires-python = ">=3.10"
license = {{ text = "MIT" }}

[tool.setuptools]
packages = ["{paket}"]

[tool.setuptools.package-data]
{paket} = ["kaynak/**/*.lua", "modul/*.so", "LICENSES.txt"]
''', encoding="utf-8")
    for eski in BAG.glob(f"{paket}-*.whl"): eski.unlink()
    kos("uv", "build", "--wheel", "-q", "--out-dir", str(BAG), cwd=dizin, env={"SOURCE_DATE_EPOCH": "315532800", "PATH": "/root/.local/bin:/usr/bin:/bin", "HOME": "/root"})
    for artik in list(dizin.glob("build")) + list(dizin.glob("*.egg-info")): shutil.rmtree(artik)
    if not (BAG / LUPA).exists(): shutil.copyfile(DEPO / "wordgrinder-fabrika/bagimlilik" / LUPA, BAG / LUPA)
    teker = next(BAG.glob(f"{paket}-*.whl"))
    (BAG / "SHA256SUMS").write_text("".join(f"{sha(w)}  {w.name}\n" for w in sorted(BAG.glob("*.whl"))), encoding="utf-8")
    (BAG / "requirements.txt").write_text("".join(
        f"{w.name.split('-')[0].replace('_', '-')}=={w.name.split('-')[1]} --hash=sha256:{sha(w)}\n" for w in sorted(BAG.glob("*.whl"))), encoding="utf-8")
    kos("uv", "pip", "install", "-q", "--python", PY, "--no-deps", "--reinstall", str(teker))
    surum = kos(PY, "-c", "import importlib.metadata as m; print(m.version('sile-lua'))").strip()
    ld = f"sile-lua-{surum}-LICENSES.txt".replace("+", "-")
    shutil.copyfile(dizin / paket / "LICENSES.txt", FAB / "lisanslar" / ld)
    u.update(paket=paket, teker=teker, kurulu_surum=surum, lisans_adi=ld)
    return u


BASLIK = '''    paket = lua.globals().package
    paket.path = f"{kok}/?.lua;{kok}/?/init.lua;{kok}/lua-libraries/?.lua"
    paket.cpath = f"{modul}/?.so"
    SU = lua.require("core.utilities")
    SU = SU[0] if isinstance(SU, tuple) else SU  # Lua 5.4'te require iki değer döndürür
'''


def beceri_yaz(u, b):
    """b: ad, sembol, eslem (Python satırları; girişte SU, lua, girdi; `return` ile biter), eslem_aciklama, girdi, sonuc,
    ornekler {id: girdi}, testte {id: testin beklediği değer}, sinif, kapsam, uclar, aciklama, gorev, islev, sinirlar, ogreti,
    test, test_yeri, kaynak_aciklama, yanlis_tur."""
    C, ad, giris = u["commit"], b["ad"], "core/utilities/init.lua"
    girinti = lambda n: "".join(" " * n + s + "\n" for s in b["eslem"].strip().splitlines())
    oracle = f'''"""Gerçek sembolün doğrudan çağrısı. Ortam: Python 3.12, lupa 2.9 içindeki LuaJIT 2.1 (beceri Lua 5.4 ile çalışır; kıyas
başka bir Lua motorudur). Kaynak: {u['repo']} commit {C}, değiştirilmemiş dosyalar commit çıkarımından yüklenir.
Kullanım: python upstream-oracle.py <commit çıkarımının kökü> <LuaJIT için derlenmiş lua-utf8.so, justenoughicu.so, rusile.so dizini>
Her örnek için `{b['sembol']}` çağrılır; sonuç Python repr olarak, kaynağın hata vermesi `!LuaError` olarak yazılır."""
import json, sys
import lupa
with lupa.allow_lua_module_loading():
    from lupa import luajit21
ORNEKLER = json.loads({json.dumps(b["ornekler"], ensure_ascii=True)!r})


def cagir(girdi, kok, modul):
    lua = luajit21.LuaRuntime(register_eval=False, register_builtins=False)
{BASLIK}{girinti(4)}

for kimlik, girdi in ORNEKLER.items():
    try:
        print(kimlik, repr(cagir(girdi, sys.argv[1], sys.argv[2])))
    except luajit21.LuaError:
        print(kimlik, "!LuaError")
'''
    Path(f"oracle-{ad}.py").write_text(oracle, encoding="utf-8")
    c = [kos(PY, f"oracle-{ad}.py", str(u["kaynak"]), str(YAPIM / "so-jit")) for _ in range(2)]
    assert c[0] == c[1], f"{ad}: kıyas iki koşuda farklı"
    Path(f"oracle-{ad}.txt").write_text(c[0], encoding="utf-8")
    bek = dict(s.split(" ", 1) for s in c[0].splitlines())
    V = []
    for k, g in b["ornekler"].items():
        assert not bek[k].startswith("!"), (ad, k, bek[k])
        deger = ast.literal_eval(bek[k])
        if k in b["testte"]: assert deger == b["testte"][k], (ad, k, deger, b["testte"][k])
        kimlik = b["sinif"][k]
        V.append({"id": k, "case": "edge" if kimlik in b.get("uclar", []) else "typical", "covers": [kimlik], "oracle": f"upstream:{k}", "input": g, "expected": deger})
    ilk = next(iter(b["ornekler"].values())); gerekli = b["girdi"]["required"][0]
    V += [{"id": "gecersiz-fazla-alan", "case": "invalid", "oracle": "sozlesme", "input": {**ilk, "ek_alan": 1}},
          {"id": "gecersiz-eksik-alan", "case": "invalid", "oracle": "sozlesme", "input": {k: v for k, v in ilk.items() if k != gerekli}},
          {"id": "gecersiz-tur", "case": "invalid", "oracle": "sozlesme", "input": {**ilk, gerekli: b["yanlis_tur"]}}]
    lupa_teker = BAG / LUPA
    R = FAB / "kaynaklar" / f"{u['kisa']}-{C}"
    dosyalar = [giris] + [y for y in u["lua"] if y != giris]
    for f in dict.fromkeys(dosyalar + [b["test"], u["lisans_dosyasi"]]):
        (R / f).parent.mkdir(parents=True, exist_ok=True)
        (R / f).write_bytes(subprocess.run(["git", "-C", str(u["kaynak"]), "show", f"{C}:{f}"], capture_output=True, check=True).stdout)
    bolumler = [k for k in b["kapsam"] if k not in b.get("uclar", [])]
    govde = f"""## Görev

{b['gorev']} Paket yalnız bu işi yapar.
{(chr(10) + 'Kaynak dosyadaki açıklama: ' + b['kaynak_aciklama'] + chr(10)) if b.get('kaynak_aciklama') else ''}
## İşlev

{b['islev']} Kaynak Lua olarak kalır ve ayrı kurulan bağımlılıktan, lupa içindeki Lua 5.4 ile çalışır.

## Sınırlar

- Girdi en çok 65.536 bayttır. Şemada olmayan alan ve tür kabul edilmez.
{b.get('sinirlar', '')}- `core/utilities/init.lua` yüklenirken SILE'ın derlenmiş modülleri (lua-utf8, justenoughicu, rusile) de yüklenir; justenoughicu sistemdeki ICU 74 kitaplığına dinamik bağlanır (linux x86_64).
- Kaynak işlevin Lua hatası verdiği girdi `INVALID_INPUT` döndürür."""
    t = {
     "COMMIT": C, "AD": ad, "SURUM": "1.0.0", "ACIKLAMA": b["aciklama"], "GOVDE": govde,
     "GIRDI_SEMASI": b["girdi"], "SONUC_SEMASI": b["sonuc"], "GOMULU": [],
     "EK_BAGIMLILIK": [
       {"ad": "lupa", "surum": "2.9", "dagitim": LUPA, "sha256": sha(lupa_teker), "spdx": "MIT",
        "hak_sahibi": "Stefan Behnel (Lupa); Lua.org, PUC-Rio (Lua)", "lisans_dosyasi": "lupa-2.9-LICENSE.txt"},
       {"ad": "sile-lua", "surum": u["kurulu_surum"], "dagitim": u["teker"].name, "sha256": sha(u["teker"]), "spdx": u["spdx"],
        "hak_sahibi": u["hak"], "lisans_dosyasi": u["lisans_adi"]}],
     "BOLUMLER": bolumler, "SINIRLAR": [], "UCLAR": b.get("uclar", []), "KAPSAM": b["kapsam"],
     "BOS_GEREKCE": {k: v for k, v in (("boundaries", "kaynağın testleri bu iş için sınır değeri örneği vermez."),
                                         ("known_edge_cases", "kaynağın testlerindeki örnekler girdi sınıfı olarak kapsanır.")) if k == "boundaries" or not b.get("uclar")},
     "VEKTORLER": V, "ORNEK_GECERLI": next(iter(b["ornekler"])), "ORNEK_GECERSIZ": "gecersiz-fazla-alan", "DOGRULUK": "sozlesme",
     "BEKLENEN_MD": f"# Beklenen sonuçlar\n\nGirdiler kaynağın kendi örnekleridir (`{b['test']}`, {b['test_yeri']}). Beklenen değerler commit {C} "
                    f"üzerindeki değiştirilmemiş `{giris}` dosyasındaki `{b['sembol']}` sembolü ayrı süreçte, LuaJIT 2.1 ile (lupa 2.9; beceri Lua 5.4 "
                    "kullanır) çağrılarak, beceri koşusundan önce alınmıştır (references/upstream-oracle.py); kıyas iki koşuda aynı çıktıyı verdi"
                    + (" ve testin kendi beklediği değerlerle aynıdır" if b["testte"] else "; kaynakta bu örnek için yazılı beklenen değer yoktur")
                    + ". `gecersiz-…` girdileri girdi şemasına dayanır.\n",
     "KAYNAK": f"Çalışan kod pakette değildir: `sile-lua {u['kurulu_surum']}` bağımlılığı aynı commit'teki Lua dosyalarını ({', '.join(u['lua'])}) "
               "değişmeden taşır; bu dosyaların yüklenirken istediği derlenmiş modüller de aynı dağıtımdadır: lua-utf8 (luautf8 0.1.6, MIT), "
               "justenoughicu (SILE'ın `justenough/justenoughicu.c` dosyası; sistemdeki ICU 74'e dinamik bağlanır, ICU lisansı Unicode-3.0) ve "
               "rusile (SILE'ın Rust sandığı). El yazımı sarmalayıcı ya da taklit modül yoktur. references/upstream/ altındaki dosyalar aynı commit'teki kaynak dosyalardır.",
     "OGRETI": b["ogreti"],
     "UPSTREAM": {
       "yerel_kok": f"kaynaklar/{u['kisa']}-{C}", "repository": u["repo"], "commit": C, "entry_path": giris, "symbol": b["sembol"],
       "calisma_yolu": f"kaynak, değişmemiş Lua dosyaları olarak `sile-lua {u['kurulu_surum']}` dağıtımından kurulur ve lupa 2.9 içindeki Lua 5.4 ile çalışır; pakete kopyalanmaz.",
       "kiyas_ortami": "Python 3.12 + lupa 2.9 (LuaJIT 2.1) ile; argüman olarak commit çıkarımının kökü ve LuaJIT için derlenmiş modüllerin dizini verilir",
       "kopya_yollari": [],
       "esleme": f"perform, `require(\"core.utilities\")` ile kaynak dosyayı Lua 5.4'e yükler ve `{b['sembol']}` çağırır; {b['eslem_aciklama']} Kaynak kod değiştirilmedi.",
       "files": [{"upstream_path": f, "role": "code"} for f in dosyalar if f != b["test"] or f == giris]
                + ([{"upstream_path": b["test"], "role": "test"}] if b["test"] not in dosyalar else [])
                + [{"upstream_path": u["lisans_dosyasi"], "role": "license", "package_path": f"licenses/{u['kisa']}-LICENSE.md"}],
       "bilesen": u["kisa"], "spdx": u["spdx"],
       "bildirim": "Skillpack contributors · MIT\n"
                   f"Bu paketin çağırdığı kod {u['repo']} deposundan alınmıştır (commit {C}, {u['spdx']}). {u['hak']}\n"
                   f"Kaynak pakete kopyalanmadı; çalışma zamanı bağımlılığı sile-lua {u['kurulu_surum']} (lisans metinleri licenses/{u['lisans_adi']}) "
                   "ve lupa 2.9 (MIT, licenses/lupa-2.9-LICENSE.txt) olarak kurulur. Değiştirilmedi.\n"
                   "sile-lua içindeki justenoughicu modülü sistemdeki ICU 74 kitaplığına dinamik bağlanır (Unicode-3.0; dağıtıma konmadı).\n"
                   "Ortam bileşenleri (jsonschema, rfc8785 ve bağımlılıkları) künyenin license.components alanında.\n"},
     "ORACLE_BETIK": oracle,
    }
    Path(f"{ad}.py").write_text(f'"""{ad}: fabrika tanımı ({u["repo"]}, kaynak değişmeden)."""\n' + "".join(f"{k} = {v!r}\n" for k, v in t.items()), encoding="utf-8")
    h = FAB / "beceriler" / ad; h.mkdir(parents=True, exist_ok=True)
    (h / "perform.py").write_text(f'''# Bağlama: {u['repo']} commit {C} kaynağı ayrı kurulu bağımlılıktan (sile-lua)
# Lua olarak, değişmeden yüklenir ve lupa içindeki Lua 5.4 ile çalışır. Bu dosyada kaynak kodu yoktur.
from pathlib import Path

import lupa
import sile_lua

with lupa.allow_lua_module_loading():  # Lua'nın derlenmiş modülleri (lua-utf8, justenoughicu, rusile) yükleyebilmesi için
    from lupa import lua54


def perform(girdi):
    kok = Path(list(sile_lua.__path__)[0]) / "kaynak"
    modul = Path(list(sile_lua.__path__)[0]) / "modul"
    lua = lua54.LuaRuntime(register_eval=False, register_builtins=False)
    try:
{BASLIK.replace("    ", "        ")}{girinti(8)}    except lua54.LuaError as hata:  # kaynak işlevin hatası INVALID_INPUT olur
        raise ValueError(str(hata)) from None
''', encoding="utf-8")
    (h / "sozlesme.md").write_text(f"# {ad} sözleşmesi\n\nGörev: {b['gorev']}\n\nKaynak: {u['repo']} commit {C}, `{giris}`, `{b['sembol']}`. "
                                   f"Kaynak Lua olarak, değişmeden, ayrı bağımlılıktan çalışır.\n\nGirdi şeması: `{json.dumps(b['girdi'], ensure_ascii=False, sort_keys=True)}`\n\n"
                                   f"Sonuç şeması: `{json.dumps(b['sonuc'], ensure_ascii=False, sort_keys=True)}`\n\nÖrnekler: yalnız kaynağın `{b['test']}` dosyasından ({b['test_yeri']}).\n", encoding="utf-8")
    return ad, len(V)


def kur(*adlar):
    for ad in adlar:
        subprocess.run([PY, "fabrika/hat.py", "kilitle", ad, str(Path.cwd() / f"{ad}.py")], cwd=DEPO / "chain", capture_output=True, check=True)
        r = subprocess.run([PY, "fabrika/hat.py", "hakem", ad], cwd=DEPO / "chain", capture_output=True, text=True)
        h = json.loads((FAB / "kayit" / ad / "hukum.json").read_text())
        cli = h.get("cli") or {}
        z = cli.get("cikti", "").split()
        print(ad, h["karar"], h.get("sayim"), (cli.get("pytest") or {}).get("ozet"), (DEPO / "chain/catalog" / z[0]).stat().st_size if cli.get("uret") == 0 and z else cli.get("cikti", "")[-300:])
        for v in h.get("vektorler", []):
            if v["karar"] != "PASS": print("   ", v["id"], v["karar"], v.get("cikis"), str(v.get("gozlenen"))[:300])
