import ast, hashlib, json, subprocess
from pathlib import Path
C = "fb41436e1db5b43a9f93d288ed361b2550408a0b"
FAB = Path("/home/user/skillpack-factory/chain/fabrika")
BAG = Path("/home/user/skillpack-factory/faz1/bagimlilik")
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
QJS = next(BAG.glob("quickjs-*.whl")); SPJ = next(BAG.glob("marp_core_js-*.whl"))
ORNEKLER = {
    "bos-metin": {"markdown": ""},
    "emoji-kisa-kodu": {"markdown": "# :heart:"},
    "izinli-html-b": {"markdown": "<b>abc</b>"},
    "izinli-html-br": {"markdown": "allow<br>break"},
    "goreli-resim": {"markdown": "<img src=\"./hello.jpg\" alt=\"Hello\" />"},
    "javascript-baglantisi": {"markdown": "<a href=\"javascript:alert(1)\">test</a>"},
}
ORACLE = '''\"\"\"Gerçek sembolün doğrudan çağrısı. Ortam: Node.js 22 ve değiştirilmemiş npm paketi @marp-team/marp-core 4.4.0
(marp-team/marp-core v4.4.0, commit %s; Marpit 3.2.3 ile). Kullanım:
    python upstream-oracle.py <içinde `npm install @marp-team/marp-core@4.4.0` (Marpit 3.2.3 sabitlenmiş) çalıştırılmış dizin>
Her örnek için `new Marp().render(markdown)` çağrılır; sonucun html ve css alanları JSON olarak yazılır.\"\"\"
import json, subprocess, sys
ORNEKLER = %s
JS = 'const { Marp } = require("@marp-team/marp-core"); const o = JSON.parse(process.argv[1]); for (const [k, g] of Object.entries(o)) { const r = new Marp().render(g.markdown); console.log(k + " " + JSON.stringify({ html: r.html, css: r.css })) }'
cikti = subprocess.run(["node", "-e", JS, json.dumps(ORNEKLER)], cwd=sys.argv[1], capture_output=True, text=True, check=True).stdout
for satir in cikti.splitlines():
    kimlik, _, deger = satir.partition(" ")
    print(kimlik, repr(json.loads(deger)))
''' % (C, json.dumps(ORNEKLER, ensure_ascii=True, indent=4))
Path("oracle-marpcore.py").write_text(ORACLE, encoding="utf-8")
c = [subprocess.run(["/home/py312/bin/python", "oracle-marpcore.py", "/tmp/claude-0/s/829310560760/scratchpad/f1/marpson"], capture_output=True, text=True, check=True).stdout for _ in range(2)]
assert c[0] == c[1]; Path("oracle-marpcore.txt").write_text(c[0], encoding="utf-8")
bek = {s.split(" ", 1)[0]: ast.literal_eval(s.split(" ", 1)[1]) for s in c[0].splitlines()}
KAPSAM = {"duz-metin": "Düz Markdown (boş metin dahil); varsayılan tema ve biçemlerle slayta çevrilir.",
          "emoji": "Emoji kısa kodu (örnek `:heart:`) ya da emoji karakteri resme çevrilir.",
          "html-izin-listesi": "Markdown içindeki HTML izin listesinden geçer: izinli etiketler kalır, zararlı olanlar etkisizleştirilir."}
SINIF = {"bos-metin": "duz-metin", "emoji-kisa-kodu": "emoji", "izinli-html-b": "html-izin-listesi", "izinli-html-br": "html-izin-listesi",
         "goreli-resim": "html-izin-listesi", "javascript-baglantisi": "html-izin-listesi"}
V = [{"id": k, "case": "typical", "covers": [SINIF[k]], "oracle": f"upstream:{k}", "input": g, "expected": bek[k]} for k, g in ORNEKLER.items()]
V += [{"id": "gecersiz-fazla-alan", "case": "invalid", "oracle": "sozlesme", "input": {"markdown": "# A", "ek_alan": 1}},
      {"id": "gecersiz-eksik-alan", "case": "invalid", "oracle": "sozlesme", "input": {}},
      {"id": "gecersiz-tur", "case": "invalid", "oracle": "sozlesme", "input": {"markdown": 1}}]
AD = "marp-core-render"
t = {
 "COMMIT": C, "AD": AD, "SURUM": "1.1.0",
 "ACIKLAMA": "Marp Core ile bir Markdown metnini Marp'ın varsayılan teması, emoji, matematik ve HTML izin listesiyle slayt HTML'ine ve CSS'ine çevirir. Marp biçiminde yazılmış bir sunumun tam biçemli slayt HTML çıktısı gerektiğinde seçilir.",
 "GOVDE": """## Görev

Bir Markdown metni Marp Core ile (`new Marp().render`) slayt HTML'ine ve CSS'ine çevrilir. Paket yalnız bu işi yapar.

## İşlev

`markdown` sunumun Markdown metnidir; çağrı `new Marp().render(markdown)` biçimindedir (varsayılan ayarlar, varsayılan tema).
Sonuç `html` ve `css` metinleridir. Kaynak JavaScript olarak kalır ve ayrı kurulan bağımlılıktan, QuickJS içinde çalışır.

## Sınırlar

- Girdi en çok 65.536 bayttır. Şemada olmayan alan ve tür kabul edilmez.
- Marp Core ve Marpit sürümleri marp-cli'nin kilit dosyasındakilerdir (4.4.0 ve 3.2.3). İçlerindeki dört CSS paketi MIT-0 lisanslıdır; MIT-0 standardın §4.4 listesinde yoktur, kullanıcı kararıyla kabul edildi.
- Emoji resimleri ve yazı tipleri çıktıda yalnız adres olarak geçer; ağdan bir şey indirilmez.
- PDF ya da sunum dosyası üretimi (marp-cli, tarayıcı ister) bu pakette yoktur.""",
 "GIRDI_SEMASI": {"type": "object", "additionalProperties": False, "required": ["markdown"], "properties": {"markdown": {"type": "string"}}},
 "SONUC_SEMASI": {"type": "object", "additionalProperties": False, "required": ["html", "css"],
                  "properties": {"html": {"type": "string"}, "css": {"type": "string"}}},
 "GOMULU": [],
 "EK_BAGIMLILIK": [
   {"ad": "quickjs", "surum": "1.19.4", "dagitim": QJS.name, "sha256": sha(QJS), "spdx": "MIT",
    "hak_sahibi": "quickjs Python paketi ve QuickJS yazarları", "lisans_dosyasi": "quickjs-1.19.4-LICENSE"},
   {"ad": "marp-core-js", "surum": "4.4.0", "dagitim": SPJ.name, "sha256": sha(SPJ), "spdx": "MIT AND MIT-0 AND BSD-2-Clause AND BSD-3-Clause AND ISC AND Apache-2.0",
    "hak_sahibi": "Marp team (Marp Core, Marpit); bağımlılıkların yazarları (MIT, MIT-0, BSD-2-Clause, BSD-3-Clause, ISC, Apache-2.0)", "lisans_dosyasi": "marp-core-js-4.4.0-LICENSES.txt"}],
 "BOLUMLER": list(KAPSAM), "SINIRLAR": [], "UCLAR": [], "KAPSAM": KAPSAM,
 "BOS_GEREKCE": {"boundaries": "kaynağın testleri bu iş için sınır değeri örneği vermez.",
                 "known_edge_cases": "kaynağın testlerindeki örnekler girdi sınıfı olarak kapsanır."},
 "VEKTORLER": V, "ORNEK_GECERLI": "emoji-kisa-kodu", "ORNEK_GECERSIZ": "gecersiz-fazla-alan", "DOGRULUK": "sozlesme",
 "BEKLENEN_MD": f"# Beklenen sonuçlar\n\nGirdiler Marp Core'un kendi testindeki örneklerdir (`test/marp.ts`: `marp().render(...)` çağrıları; boş metin, `# :heart:`, HTML izin listesi örnekleri). "
                f"Beklenen değerler değiştirilmemiş npm paketi @marp-team/marp-core 4.4.0 (commit {C}) Node.js ile ayrı süreçte çalıştırılarak, "
                "beceri koşusundan önce alınmıştır (references/upstream-oracle.py); kıyas iki koşuda aynı çıktıyı verdi. `gecersiz-…` girdileri girdi şemasına dayanır.\n",
 "KAYNAK": "Çalışan kod pakette değildir: `marp-core-js 4.4.0` bağımlılığı, npm'deki değiştirilmemiş @marp-team/marp-core 4.4.0 paketinin ve bağımlılıklarının (Marpit 3.2.3 dahil 27 paket; lisansları MIT, BSD-2-Clause, BSD-3-Clause, ISC, Apache-2.0 ve dört pakette MIT-0: @csstools/postcss-is-pseudo-class, @csstools/selector-resolve-nested, @csstools/selector-specificity ve postcss-nesting) esbuild ile tek dosyaya toplanmış halidir. Marp (marp-team/marp-cli, commit ffc4128626cbc64965fe1cc805717c6d4438c384) dönüştürmeyi Marp Core'a yaptırır. references/upstream/ altındaki marp.ts aynı sürümün kaynak dosyasıdır.",
 "OGRETI": "Sonuç, Marp Core'un `render` işlevinin aynı metinle döndürdüğü `html` ve `css` değerleridir.",
 "UPSTREAM": {
   "yerel_kok": f"kaynaklar/marp-core-{C}", "repository": "https://github.com/marp-team/marp-core", "commit": C,
   "entry_path": "src/marp.ts", "symbol": "Marp.render",
   "calisma_yolu": "kaynak, npm paketinden tek dosyaya toplanmış JavaScript olarak `marp-core-js 4.4.0` dağıtımından kurulur ve QuickJS (quickjs 1.19.4) içinde çalışır; pakete kopyalanmaz.",
   "kiyas_ortami": "Node.js 22 ve `npm install @marp-team/marp-core@4.4.0` (Marpit 3.2.3 sabitlenmiş) yapılmış bir dizinle; dizin argüman olarak verilir",
   "kopya_yollari": [],
   "esleme": "perform, JavaScript dosyasını QuickJS'e yükler, `new Marp().render(markdown)` çağırır ve `html` ile `css` alanlarını verir. Kaynak kod değiştirilmedi.",
   "files": [{"upstream_path": "src/marp.ts", "role": "code"}, {"upstream_path": "test/marp.ts", "role": "test"},
             {"upstream_path": "LICENSE", "role": "license", "package_path": "licenses/marp-core-LICENSE"}],
   "bilesen": "marp-core", "spdx": "MIT",
   "bildirim": "Skillpack contributors · MIT\n"
               f"Bu paketin çağırdığı kod Marp Core'dan alınmıştır (https://github.com/marp-team/marp-core commit {C}, v4.4.0, MIT). Copyright (c) 2018 Marp team (marp-team@marp.app)\n"
               "Kaynak pakete kopyalanmadı; çalışma zamanı bağımlılığı marp-core-js 4.4.0 (lisans metinleri licenses/marp-core-js-4.4.0-LICENSES.txt) "
               "ve quickjs 1.19.4 (MIT, licenses/quickjs-1.19.4-LICENSE) olarak kurulur. Değiştirilmedi.\n"
               "MIT-0 lisanslı parçalar: @csstools/postcss-is-pseudo-class, @csstools/selector-resolve-nested, @csstools/selector-specificity ve postcss-nesting.\n"
               "Ortam bileşenleri (jsonschema, rfc8785 ve bağımlılıkları) künyenin license.components alanında.\n"},
 "ORACLE_BETIK": ORACLE,
}
Path(f"{AD}.py").write_text(f'"""{AD}: fabrika tanımı (Marp Core, kaynak değişmeden)."""\n' + "".join(f"{k} = {v!r}\n" for k, v in t.items()), encoding="utf-8")
h = FAB / "beceriler" / AD; h.mkdir(parents=True, exist_ok=True)
(h / "perform.py").write_text(f'''# Bağlama: Marp Core (https://github.com/marp-team/marp-core commit {C}, @marp-team/marp-core 4.4.0) ayrı kurulu
# bağımlılıktan (marp-core-js) JavaScript olarak yüklenir ve QuickJS içinde çalışır. Bu dosyada kaynak kodu yoktur.
import json
from pathlib import Path

import marp_core_js
import quickjs


def perform(girdi):
    kaynak = (Path(list(marp_core_js.__path__)[0]) / "marp-core.bundle.js").read_text(encoding="utf-8")
    js = quickjs.Context()
    js.module(kaynak + '\\nglobalThis.beceri = function (markdown) {{ const r = new Marp().render(markdown); return JSON.stringify({{ html: r.html, css: r.css }}) }}')
    return json.loads(js.get("beceri")(girdi["markdown"]))
''', encoding="utf-8")
(h / "sozlesme.md").write_text(f"# {AD} sözleşmesi\n\nGörev: Markdown metnini Marp Core ile slayt HTML ve CSS'ine çevirmek (https://github.com/marp-team/marp-core commit {C}, v4.4.0, `src/marp.ts`, `Marp.render`). Kaynak JavaScript olarak, değişmeden, ayrı bağımlılıktan çalışır. Girdi `markdown`; sonuç `html` ve `css`. Örnekler yalnız kaynağın `test/marp.ts` dosyasındandır.\n", encoding="utf-8")
print("yazıldı", len(V))
