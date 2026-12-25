"""wordgrinder-splitstring: fabrika tanımı. Beklenen değerler WordGrinder 0.8'deki gerçek sembol çağrısından alındı."""
COMMIT = "ada51b4d4192fcfaf53f778f126b81e9b901ad94"
GOMULU = []
DOGRULUK = "sozlesme"
EK_BAGIMLILIK = [{"ad": "lupa", "surum": "2.9",
                  "dagitim": "lupa-2.9-cp312-cp312-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl",
                  "sha256": "0c3881d11fb341a5f7ef3c5d3a353e0528bb879f2cca857f6e2b7674d9c27785",
                  "spdx": "MIT", "hak_sahibi": "Stefan Behnel (Lupa); Lua.org, PUC-Rio (Lua)",
                  "lisans_dosyasi": "lupa-2.9-LICENSE.txt"}]
SINIR_NOTU = ("- Girdi en çok 65.536 bayttır. Şemada olmayan alan ve tür kabul edilmez; kabul edilen türler kaynak "
              "örneklerinde görülenlerdir.\n- Lua kaynağı Lua 5.1 ile (lupa 2.9 içindeki yorumlayıcı) çalışır. Saat, saat "
              "dilimi ve yerel ayar kullanılmaz.")
# ---- Tasarım (yürütücü oturum): kimlik, şemalar, belge metinleri
AD = "wordgrinder-splitstring"
SURUM = "1.0.0"
SEMBOL = "SplitString"
KOD = ["src/lua/utils.lua"]
TEST = "tests/utils.lua"
TEST_YERI = "`SplitString` satırı"
KOPYA = "src/lua/utils.lua: satır 116-131"
ESLEME = ("Lua satırlarını Lua 5.1'e yükler, `SplitString(str, delim)` çağırır ve dönen Lua tablosunu sırayla listeye "
          "çevirir (sabit çıktı eşlemesi).")
BEKLENEN_EK = ""
ACIKLAMA = ("WordGrinder SplitString işleviyle bir metni Lua deseniyle verilen ayırıcıdan böler ve parçaların listesini "
            "verir. Bir metnin WordGrinder'ın kuralıyla, Lua deseni olan bir ayırıcıya göre parçalanması gerektiğinde seçilir.")
GOVDE = f"""## Görev

Bir metin WordGrinder yazı uygulamasının `SplitString` işleviyle ayırıcıdan bölünür. Paket yalnız bu işi yapar.

Kaynak dosyadaki açıklama: Splits a string by specifying the delimiter pattern.

## İşlev

Girdi alanları işlevin argümanlarıdır; çağrı `SplitString(str, delim)` biçimindedir. `delim` bir Lua desenidir
(örnek `%s` boşluk karakteri). Sonuç parçaların dizisidir. İşlev Lua ile yazılıdır ve Lua olarak çalışır; kod
WordGrinder deposundaki tanımın değiştirilmemiş kopyasıdır.

## Sınırlar

{SINIR_NOTU}
- Ayırıcı metinde hiç geçmiyorsa sonuç tek öğeli dizidir (metnin kendisi).
- Geçersiz Lua deseni kaynak işlevde Lua hatası verir; yanıt `INTERNAL_ERROR`, çıkış kodu 3 olur."""
GIRDI_SEMASI = {"type": "object", "additionalProperties": False, "required": ["str", "delim"],
                "properties": {"str": {"type": "string"}, "delim": {"type": "string"}}}
SONUC_SEMASI = {"type": "array", "items": {"type": "string"}}
OGRETI = ("Sonuç, kaynak `SplitString` işlevinin aynı argümanlarla döndürdüğü parçalardır: metin, ayırıcı deseninin "
          "her eşleşmesinden bölünür.")
# ---- Test: kapsam kimlikleri, vektörler, kıyas betiği
BOLUMLER = ["ayirici-gecer"]
SINIRLAR = []
UCLAR = []
KAPSAM = {"ayirici-gecer": "Ayırıcı deseni metinde en az bir kez eşleşir; metin her eşleşmeden bölünür."}
BOS_GEREKCE = {"boundaries": "WordGrinder'ın testi bu işlev için sınır değeri örneği vermez.",
               "known_edge_cases": "WordGrinder'ın testindeki tek örnek girdi sınıfı olarak kapsanır."}
VEKTORLER = [
    {"id": "one-two-three", "case": "typical", "covers": ["ayirici-gecer"], "oracle": "upstream:one-two-three",
     "input": {"str": "one two three", "delim": "%s"}, "expected": ["one", "two", "three"]},
    {"id": "gecersiz-fazla-alan", "case": "invalid", "oracle": "sozlesme",
     "input": {"str": "one two three", "delim": "%s", "ek_alan": 1}},
    {"id": "gecersiz-eksik-alan", "case": "invalid", "oracle": "sozlesme", "input": {"str": "one two three"}},
    {"id": "gecersiz-tur", "case": "invalid", "oracle": "sozlesme", "input": {"str": "one two three", "delim": 1}},
]
ORNEK_GECERLI = "one-two-three"
ORNEK_GECERSIZ = "gecersiz-fazla-alan"
ORACLE_BETIK = r'''"""Gerçek sembolün doğrudan çağrısı. Ortam: Python 3.12, PyPI lupa==2.9 (Lua 5.1). Kullanım:
    python upstream-oracle.py <wordgrinder commit ada51b4d4192fcfaf53f778f126b81e9b901ad94 çıkarımındaki src/lua/utils.lua yolu>
Dosyanın tamamı değiştirilmeden yüklenir; yüklenebilmesi için yalnız boş `wg` ve `Cmd` tabloları tanımlanır.
Çıktı eşlemesi: dönen Lua tablosu sırayla listeye çevrilir."""
import sys
import lupa.lua51
lua = lupa.lua51.LuaRuntime(register_eval=False, register_builtins=False)
lua.execute("wg = {} Cmd = {}")
lua.execute(open(sys.argv[1], encoding="utf-8").read())
islev = lua.globals().SplitString
ORNEKLER = {
    'one-two-three': {'str': 'one two three', 'delim': '%s'},
}
for kimlik, girdi in ORNEKLER.items():
    try:
        print(kimlik, repr(list(islev(girdi['str'], girdi['delim']).values())))
    except Exception as hata:
        print(kimlik, type(hata).__name__)
'''
# ---- Tasarım (yürütücü oturum): köken ve lisans kaydı
BEKLENEN_MD = f"""# Beklenen sonuçlar

Girdiler WordGrinder'ın kendi testindeki örneklerdir (`{TEST}`, {TEST_YERI}; kopyası references/upstream/{TEST}).
Beklenen değerler WordGrinder 0.8 (commit {COMMIT}) içindeki değiştirilmemiş `{KOD[0]}` dosyasının tamamı ayrı süreçte
Lua 5.1'e (lupa 2.9) yüklenip gerçek `{SEMBOL}` sembolü doğrudan çağrılarak, beceri koşusundan önce alınmıştır
(references/upstream-oracle.py) ve aynı testteki beklenen değerlerle uyuşur. {BEKLENEN_EK}`gecersiz-…` girdileri girdi
şemasına dayanır.
"""
KAYNAK = (f"Kopyalanan Lua satırları: {KOPYA}. Etiket: 0.8. Lua kaynağı Python'a çevrilmedi; tool/main.py içinde metin "
          "olarak durur ve çalışma anında Lua 5.1'e yüklenir. WordGrinder'ın C tarafı (`wg.*`), minizip, zlib ve wcwidth "
          "pakete alınmadı ve kullanılmaz. Kıyas, WordGrinder'ın kendi ikilisiyle değil lupa içindeki Lua 5.1 ile yapıldı.")
UPSTREAM = {
    "yerel_kok": f"kaynaklar/wordgrinder-{COMMIT}",
    "repository": "https://github.com/davidgiven/wordgrinder",
    "commit": COMMIT,
    "entry_path": KOD[0],
    "symbol": SEMBOL,
    "calisma_yolu": ("kopyalanan Lua satırları tool/main.py içinde durur ve lupa 2.9 (Lua 5.1) çalışma zamanı "
                     "bağımlılığıyla aynı süreçte çalışır; WordGrinder kurulmaz."),
    "kiyas_ortami": ("PyPI lupa==2.9 kurulu Python 3.12 ortamında; argüman olarak commit çıkarımındaki "
                     f"{KOD[0]} yolu verilir"),
    "kopya_yollari": ["tool/main.py"],
    "esleme": (f"perform, {ESLEME} Lua satırları değiştirilmeden kopyalandı; dosyanın öteki satırları alınmadı. Pakete "
               "ait tek kod bağlamadır: `lupa.lua51` içe aktarması ve `perform` işlevi; yalnız girdi-çıktı uyarlaması yapar."),
    "files": [{"upstream_path": yol, "role": "code"} for yol in KOD] + [
        {"upstream_path": TEST, "role": "test"},
        {"upstream_path": "licenses/COPYING.WordGrinder", "role": "license",
         "package_path": "licenses/wordgrinder-COPYING.WordGrinder"}],
    "bilesen": "wordgrinder",
    "spdx": "MIT",
    "bildirim": (
        "Skillpack contributors · MIT\n"
        "Bu pakette üçüncü taraf malzeme vardır: Lua kaynağı WordGrinder'dan alınmıştır "
        f"(https://github.com/davidgiven/wordgrinder commit {COMMIT}, 0.8, MIT).\n"
        "Copyright © 2007-2009 David Given\n"
        "Kopyalanan Lua satırları tool/main.py içindedir ve değiştirilmemiştir. Değişmemiş kaynak dosyalar "
        "references/upstream/ altında, lisans metni licenses/wordgrinder-COPYING.WordGrinder içindedir.\n"
        "lupa 2.9 (MIT), Stefan Behnel (Lupa); Lua.org, PUC-Rio (Lua): çalışma zamanı bağımlılığı, pakete kopyalanmadı; "
        "lisans metni licenses/lupa-2.9-LICENSE.txt. Değiştirilmedi.\n"
        "Ortam bileşenleri (jsonschema, rfc8785 ve bağımlılıkları) künyenin license.components alanında.\n"),
}
