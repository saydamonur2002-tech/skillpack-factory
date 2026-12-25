import ast, hashlib, json, subprocess
from pathlib import Path
C = "0d4ad4ef3074abb3fba80957908c8bff31e724bd"
FAB = Path("/home/user/skillpack-factory/chain/fabrika")
BAG = Path("/home/user/skillpack-factory/faz1/bagimlilik")
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
QJS = next(BAG.glob("quickjs-*.whl")); SPJ = next(BAG.glob("marpit_js-*.whl"))
ORNEKLER = {
    "arka-plan-resmi": {"markdown": "![bg](test)"},
    "bulanik-resim": {"markdown": "![blur](test)"},
}
ORACLE = '''\"\"\"Gerçek sembolün doğrudan çağrısı. Ortam: Node.js 22 ve değiştirilmemiş npm paketi @marp-team/marpit 3.2.3
(marp-team/marpit v3.2.3, commit %s). Kullanım:
    python upstream-oracle.py <içinde `npm install @marp-team/marpit@3.2.3` çalıştırılmış dizin>
Her örnek için `new Marpit().render(markdown)` çağrılır; sonucun html ve css alanları JSON olarak yazılır.\"\"\"
import json, subprocess, sys
ORNEKLER = %s
JS = 'const { Marpit } = require("@marp-team/marpit"); const o = JSON.parse(process.argv[1]); for (const [k, g] of Object.entries(o)) { const r = new Marpit().render(g.markdown); console.log(k + " " + JSON.stringify({ html: r.html, css: r.css })) }'
cikti = subprocess.run(["node", "-e", JS, json.dumps(ORNEKLER)], cwd=sys.argv[1], capture_output=True, text=True, check=True).stdout
for satir in cikti.splitlines():
    kimlik, _, deger = satir.partition(" ")
    print(kimlik, repr(json.loads(deger)))
''' % (C, json.dumps(ORNEKLER, ensure_ascii=True, indent=4))
Path("oracle-marp.py").write_text(ORACLE, encoding="utf-8")
c = [subprocess.run(["/home/py312/bin/python", "oracle-marp.py", "/tmp/claude-0/s/829310560760/scratchpad/f1/marpson"], capture_output=True, text=True, check=True).stdout for _ in range(2)]
assert c[0] == c[1]; Path("oracle-marp.txt").write_text(c[0], encoding="utf-8")
bek = {s.split(" ", 1)[0]: ast.literal_eval(s.split(" ", 1)[1]) for s in c[0].splitlines()}
KAPSAM = {"arka-plan-resmi": "Resim `bg` anahtar sözcüğüyle verilir; slaydın arka planı olur.",
          "resim-suzgeci": "Resim bir CSS süzgeç anahtar sözcüğüyle (örnek `blur`) verilir; resme süzgeç biçemi eklenir."}
SINIF = {"arka-plan-resmi": "arka-plan-resmi", "bulanik-resim": "resim-suzgeci"}
V = [{"id": k, "case": "typical", "covers": [SINIF[k]], "oracle": f"upstream:{k}", "input": g, "expected": bek[k]} for k, g in ORNEKLER.items()]
V += [{"id": "gecersiz-fazla-alan", "case": "invalid", "oracle": "sozlesme", "input": {"markdown": "# A", "ek_alan": 1}},
      {"id": "gecersiz-eksik-alan", "case": "invalid", "oracle": "sozlesme", "input": {}},
      {"id": "gecersiz-tur", "case": "invalid", "oracle": "sozlesme", "input": {"markdown": 1}}]
AD = "marp-marpit-render"
t = {
 "COMMIT": C, "AD": AD, "SURUM": "1.1.0",
 "ACIKLAMA": "Marp'ın çekirdeği Marpit ile bir Markdown metnini slayt HTML'ine ve CSS'ine çevirir. Markdown ile yazılmış bir sunumun slayt sayfalarına (section) dönüştürülmüş HTML ve biçem çıktısı gerektiğinde seçilir.",
 "GOVDE": """## Görev

Bir Markdown metni, Marp'ın dönüştürme çekirdeği Marpit ile (`new Marpit().render`) slayt HTML'ine ve CSS'ine çevrilir. Paket yalnız bu işi yapar.

## İşlev

`markdown` sunumun Markdown metnidir; çağrı `new Marpit().render(markdown)` biçimindedir (varsayılan ayarlar). Sonuç `html`
(her slayt bir `section`) ve `css` metinleridir. Kaynak JavaScript olarak kalır ve ayrı kurulan bağımlılıktan, QuickJS içinde çalışır.

## Sınırlar

- Girdi en çok 65.536 bayttır. Şemada olmayan alan ve tür kabul edilmez.
- Marpit sürümü marp-cli'nin kilit dosyasındaki 3.2.3'tür. İçindeki dört CSS paketi MIT-0 lisanslıdır; MIT-0 standardın §4.4 listesinde yoktur, kullanıcı kararıyla kabul edildi.
- Tema eklenmez, ayar verilmez; PDF ya da sunum dosyası üretimi (marp-cli, tarayıcı ister) bu pakette yoktur.""",
 "GIRDI_SEMASI": {"type": "object", "additionalProperties": False, "required": ["markdown"], "properties": {"markdown": {"type": "string"}}},
 "SONUC_SEMASI": {"type": "object", "additionalProperties": False, "required": ["html", "css"],
                  "properties": {"html": {"type": "string"}, "css": {"type": "string"}}},
 "GOMULU": [],
 "EK_BAGIMLILIK": [
   {"ad": "quickjs", "surum": "1.19.4", "dagitim": QJS.name, "sha256": sha(QJS), "spdx": "MIT",
    "hak_sahibi": "quickjs Python paketi ve QuickJS yazarları", "lisans_dosyasi": "quickjs-1.19.4-LICENSE"},
   {"ad": "marpit-js", "surum": "3.2.3", "dagitim": SPJ.name, "sha256": sha(SPJ), "spdx": "MIT AND MIT-0 AND BSD-2-Clause AND ISC",
    "hak_sahibi": "Marp team (Marpit); bağımlılıkların yazarları (MIT, MIT-0, BSD-2-Clause, ISC)", "lisans_dosyasi": "marpit-js-3.2.3-LICENSES.txt"}],
 "BOLUMLER": list(KAPSAM), "SINIRLAR": [], "UCLAR": [], "KAPSAM": KAPSAM,
 "BOS_GEREKCE": {"boundaries": "kaynağın testleri bu iş için sınır değeri örneği vermez.",
                 "known_edge_cases": "kaynağın testlerindeki örnekler girdi sınıfı olarak kapsanır."},
 "VEKTORLER": V, "ORNEK_GECERLI": "arka-plan-resmi", "ORNEK_GECERSIZ": "gecersiz-fazla-alan", "DOGRULUK": "sozlesme",
 "BEKLENEN_MD": f"# Beklenen sonuçlar\n\nGirdiler Marpit'in kendi testindeki örneklerdir (`test/marpit.js`: `new Marpit().render('![bg](test)')`, `render('![blur](test)')`). "
                f"Beklenen değerler değiştirilmemiş npm paketi @marp-team/marpit 3.2.3 (commit {C}) Node.js ile ayrı süreçte çalıştırılarak, "
                "beceri koşusundan önce alınmıştır (references/upstream-oracle.py); kıyas iki koşuda aynı çıktıyı verdi. `gecersiz-…` girdileri girdi şemasına dayanır.\n",
 "KAYNAK": "Çalışan kod pakette değildir: `marpit-js 3.2.3` bağımlılığı, npm'deki değiştirilmemiş @marp-team/marpit 3.2.3 paketinin ve bağımlılıklarının esbuild ile tek dosyaya toplanmış halidir (20 paket; lisansları MIT, BSD-2-Clause, ISC ve dört pakette MIT-0: @csstools/postcss-is-pseudo-class, @csstools/selector-resolve-nested, @csstools/selector-specificity ve postcss-nesting). Marp (marp-team/marp-cli, commit ffc4128626cbc64965fe1cc805717c6d4438c384) dönüştürmeyi Marpit'e yaptırır. references/upstream/ altındaki marpit.js aynı sürümün kaynak dosyasıdır.",
 "OGRETI": "Sonuç, Marpit'in `render` işlevinin aynı metinle döndürdüğü `html` ve `css` değerleridir.",
 "UPSTREAM": {
   "yerel_kok": f"kaynaklar/marpit-{C}", "repository": "https://github.com/marp-team/marpit", "commit": C,
   "entry_path": "src/marpit.js", "symbol": "Marpit.render",
   "calisma_yolu": "kaynak, npm paketinden tek dosyaya toplanmış JavaScript olarak `marpit-js 3.2.3` dağıtımından kurulur ve QuickJS (quickjs 1.19.4) içinde çalışır; pakete kopyalanmaz.",
   "kiyas_ortami": "Node.js 22 ve `npm install @marp-team/marpit@3.2.3` yapılmış bir dizinle; dizin argüman olarak verilir",
   "kopya_yollari": [],
   "esleme": "perform, JavaScript dosyasını QuickJS'e yükler, `new Marpit().render(markdown)` çağırır ve `html` ile `css` alanlarını verir. Kaynak kod değiştirilmedi.",
   "files": [{"upstream_path": "src/marpit.js", "role": "code"}, {"upstream_path": "test/marpit.js", "role": "test"},
             {"upstream_path": "LICENSE", "role": "license", "package_path": "licenses/marpit-LICENSE"}],
   "bilesen": "marpit", "spdx": "MIT",
   "bildirim": "Skillpack contributors · MIT\n"
               f"Bu paketin çağırdığı kod Marpit'ten alınmıştır (https://github.com/marp-team/marpit commit {C}, v3.2.3, MIT). Copyright (c) 2018- Marp team (marp-team@marp.app)\n"
               "Kaynak pakete kopyalanmadı; çalışma zamanı bağımlılığı marpit-js 3.2.3 (lisans metinleri licenses/marpit-js-3.2.3-LICENSES.txt) "
               "ve quickjs 1.19.4 (MIT, licenses/quickjs-1.19.4-LICENSE) olarak kurulur. Değiştirilmedi.\n"
               "MIT-0 lisanslı parçalar: @csstools/postcss-is-pseudo-class, @csstools/selector-resolve-nested, @csstools/selector-specificity ve postcss-nesting.\n"
               "Ortam bileşenleri (jsonschema, rfc8785 ve bağımlılıkları) künyenin license.components alanında.\n"},
 "ORACLE_BETIK": ORACLE,
}
Path(f"{AD}.py").write_text(f'"""{AD}: fabrika tanımı (Marp çekirdeği Marpit, kaynak değişmeden)."""\n' + "".join(f"{k} = {v!r}\n" for k, v in t.items()), encoding="utf-8")
h = FAB / "beceriler" / AD; h.mkdir(parents=True, exist_ok=True)
(h / "perform.py").write_text(f'''# Bağlama: Marp'ın çekirdeği Marpit (https://github.com/marp-team/marpit commit {C}, @marp-team/marpit 3.2.3) ayrı kurulu
# bağımlılıktan (marpit-js) JavaScript olarak yüklenir ve QuickJS içinde çalışır. Bu dosyada kaynak kodu yoktur.
import json
from pathlib import Path

import marpit_js
import quickjs


def perform(girdi):
    kaynak = (Path(list(marpit_js.__path__)[0]) / "marpit.bundle.js").read_text(encoding="utf-8")
    js = quickjs.Context()
    js.module(kaynak + '\\nglobalThis.beceri = function (markdown) {{ const r = new Marpit().render(markdown); return JSON.stringify({{ html: r.html, css: r.css }}) }}')
    return json.loads(js.get("beceri")(girdi["markdown"]))
''', encoding="utf-8")
(h / "sozlesme.md").write_text(f"# {AD} sözleşmesi\n\nGörev: Markdown metnini Marp'ın çekirdeği Marpit ile slayt HTML ve CSS'ine çevirmek (https://github.com/marp-team/marpit commit {C}, v3.2.3, `src/marpit.js`, `Marpit.render`). Kaynak JavaScript olarak, değişmeden, ayrı bağımlılıktan çalışır. Girdi `markdown`; sonuç `html` ve `css`. Örnekler yalnız kaynağın `test/marpit.js` dosyasındandır.\n", encoding="utf-8")
print("yazıldı", len(V))
