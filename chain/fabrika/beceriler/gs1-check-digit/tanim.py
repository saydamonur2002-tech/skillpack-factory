from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "gs1-check-digit"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute or verify the GS1 mod-10 check digit of GTIN-8, GTIN-12, GTIN-13, GTIN-14 and SSCC-18 keys "
            "in a column of the shared table and append the result as a new column. Use it for barcode data checks.")
GOVDE = (
    "GS1 anahtarlarının (GTIN-8, GTIN-12, GTIN-13, GTIN-14, SSCC-18) mod-10 kontrol hanesini hesaplar ya da "
    "doğrular; sonucu `output_column` adıyla tek yeni sütun olarak tablonun en sonuna ekler. Diğer sütunlar ve "
    "satır sırası değişmez. Kaynak: GS1 Genel Şartnamesi, kontrol hanesi hesabı.\n\n"
    "Girdi: `table`, `code_column`, `mode` (`compute` ya da `verify`) ve `output_column`; başka alan yoktur.\n\n"
    "- Hücre yalnız ASCII rakamlarıdır (`^[0-9]+$`); boşluk, tire, parantez ya da uygulama tanımlayıcısı (`(00)`) "
    "yoktur. Hücre sayı değil metindir: baştaki sıfırlar korunur ve sayılır; ondalık metin deseni uygulanmaz.\n"
    "- `compute`: hücre kontrol hanesiz veridir, uzunluk 7, 11, 12, 13 ya da 17. Çıkış hücresi: veri + "
    "hesaplanan hane.\n"
    "- `verify`: hücre kontrol haneli tam anahtardır, uzunluk 8, 12, 13, 14 ya da 18. Çıkış hücresi: son hane "
    "hesaplanan haneye eşitse `valid`, değilse `invalid`.\n"
    "- Hesap: veri hanelerinin (kontrol hanesi hariç) en sağdakinden sola doğru ağırlıklar 3, 1, 3, 1, …; toplam "
    "= Σ hane × ağırlık; kontrol hanesi = (10 − toplam mod 10) mod 10. Örnek: `400638133393` → toplam 89 → hane "
    "`1` (`4006381333931`).\n"
    "- Desene ya da kipin uzunluklarına uymayan hücre bütün girdiyi geçersiz yapar; `verify`da yalnız kontrol "
    "hanesi uyuşmazlığı `invalid` sonucunu verir.\n"
    "- `mode` satır olmasa da doğrulanır. Satırsız tablo: yalnız sütun adı eklenir.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; `code_column` tabloda vardır; `output_column` tabloda yoktur. "
    "Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "code_column", "mode", "output_column"],
    "description": "Tablo, anahtar sütununun adı, kip (compute ya da verify) ve eklenecek sütunun adı.",
    "properties": {"table": TABLO, "code_column": SUTUN_ADI, "mode": {"enum": ["compute", "verify"]},
                   "output_column": SUTUN_ADI},
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["compute", "verify"]
SINIRLAR = ["compute-lengths", "no-rows", "verify-lengths"]
UCLAR = ["ascii-digits-only", "check-digit-zero", "leading-zeros", "verify-mismatch", "weight-from-right"]
KAPSAM = {
    "compute": "Beş anahtar türünün GS1 örnek verileri (GTIN-8 `9638507`, GTIN-12 `03600029145`, GTIN-13 "
               "`400638133393`, GTIN-14 `1001234567890`, SSCC-18 `37610425002123456`) tam anahtara tamamlanır.",
    "verify": "Aynı anahtarlar ve son hanesi bozulmuş kopyaları `valid` / `invalid` olarak işaretlenir.",
    "compute-lengths": "`compute`ta 7, 11, 12, 13, 17 haneli veri geçerli; hemen dışı 6, 8, 10, 14, 16, 18 "
                       "INVALID_INPUT.",
    "verify-lengths": "`verify`da 8, 12, 13, 14, 18 haneli anahtar geçerli; hemen dışı 7, 9, 11, 15, 17, 19 "
                      "INVALID_INPUT.",
    "no-rows": "Satırsız tablo iki kipte de yalnız sütun adını ekler; `output_column` tabloda varsa ya da "
               "`code_column` yoksa satırsız da INVALID_INPUT.",
    "check-digit-zero": "Toplam 10'un katıyken dış `mod 10` hane `0` verir (`1234567` → 60 → `0`), 10 değil.",
    "leading-zeros": "Baştaki sıfırlar korunur ve sayılır; sıfır önekleri ağırlığı değiştirmez, aynı hane çıkar.",
    "weight-from-right": "Ağırlık sağdan sayılır: `4` ile başlayan sıfırlı veride en soldaki hane tek uzunlukta "
                         "3, 12 hanede 1 ağırlık alır (`8` ve `6`).",
    "verify-mismatch": "Bir anahtarın on olası son hanesinden yalnız biri `valid`; hatalı hane girdiyi geçersiz "
                       "yapmaz.",
    "ascii-digits-only": "Tam genişlik, Arap-Hint ve üst simge rakamlar, sondaki satır sonu, boşluk, tire ve "
                         "`(00)` INVALID_INPUT; boş hücre de.",
}
ORNEK_GECERLI = "compute"
ORNEK_GECERSIZ = "compute-length-8"
OGRETI = ("Kontrol hanesi, veri hanelerinin sağdan başlayarak 3 ve 1 ağırlıklarıyla toplamını bir sonraki 10'un "
          "katına tamamlayan hanedir; toplam zaten 10'un katıysa hane 0'dır. Ağırlık sağdan sayıldığı için baştaki "
          "sıfırlar sonucu değiştirmez ama uzunluğa sayılır. Kip, hücre uzunluğunu belirler: `compute` veri, "
          "`verify` tam anahtar bekler; uzunluğu uymayan tek hücre bütün girdiyi reddeder.")
KAYNAK = ("GS1 Genel Şartnamesi, 7.9 kontrol hanesi hesabı (mod-10, sağdan 3-1 ağırlık). GS1 örnek anahtarları: "
          "GTIN-13 `4006381333931` (sözleşmedeki örnek), GTIN-8 `96385074`, GTIN-12 `036000291452`, GTIN-14 "
          "`10012345678902`, SSCC `376104250021234569`, GTIN-13 `5012345678900`. Beklenen sonuçlar beceri "
          "koşusundan önce elle, hane hane ağırlıklı toplamla hesaplandı; toplamlar yalnız aritmetik denetimi için "
          "ayrı bir küçük toplama dökümüyle karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: veri haneleri sağdan sola 3, 1, 3, 1, … ile çarpılıp toplandı; hane = (10 − toplam mod 10) mod 10.
Döküm sağdan sola yazıldı (ilk terim en sağdaki hane × 3).

Varsayımlar (sözleşme açıkça söylemiyor):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`; yeni sütun en sona eklenir.
- Desen ve uzunluk kuralı yalnız `code_column` hücrelerine uygulanır; diğer sütunlar denetlenmeden olduğu gibi
  kalır (vektörlerde diğer sütunlar sıradan ürün adlarıdır).
- `^[0-9]+$` tam eşleşmedir: sondaki `\\n` de rakam değildir (sözleşme: yalnız ASCII rakamları).

## compute
- `9638507`: 7×3 + 0×1 + 5×3 + 8×1 + 3×3 + 6×1 + 9×3 = 21+0+15+8+9+6+27 = 86 → 4 → `96385074`.
- `03600029145`: 5×3 + 4 + 1×3 + 9 + 2×3 + 0 + 0 + 0 + 6×3 + 3 + 0 = 15+4+3+9+6+18+3 = 58 → 2 → `036000291452`.
- `400638133393`: sözleşmedeki örnek, toplam 89 → 1 → `4006381333931`.
- `1001234567890`: 0 + 9 + 8×3 + 7 + 6×3 + 5 + 4×3 + 3 + 2×3 + 1 + 0 + 0 + 1×3 = 88 → 2 → `10012345678902`.
- `37610425002123456`: 18+5+12+3+6+1+6+0+0+5+6+4+0+1+18+7+9 = 101 → 9 → `376104250021234569`.

## verify
`4006381333931` valid; `4006381333932` invalid (hesaplanan 1); `96385074` valid; `036000291452` valid;
`10012345678902` valid; `376104250021234569` valid; `376104250021234568` invalid (hesaplanan 9).

## compute-lengths
`1234567` (7): 21+6+15+4+9+2+3 = 60 → 0 → `12345670`. `12345678901` (11): 3+0+27+8+21+6+15+4+9+2+3 = 98 → 2 →
`123456789012`. `123456789012` (12): 6+1+0+9+24+7+18+5+12+3+6+1 = 92 → 8 → `1234567890128`. `1234567890123` (13):
9+2+3+0+27+8+21+6+15+4+9+2+3 = 109 → 1 → `12345678901231`. `12345678901234567` (17): 21+6+15+4+9+2+3+0+27+8+21+6+
15+4+9+2+3 = 155 → 5 → `123456789012345675`.
Hemen dışı (compute): 6, 8, 10, 14, 16, 18 hane → INVALID_INPUT (8, 14 ve 18 verify uzunluğudur ama compute'ta
geçersiz).

## verify-lengths
Yukarıdaki beş tam anahtar (8, 12, 13, 14, 18 hane) → hepsi valid. Hemen dışı: 7, 9, 11, 15, 17, 19 hane →
INVALID_INPUT (7, 11 ve 17 compute uzunluğudur ama verify'da geçersiz).

## no-rows
columns [urun, kod], rows [] → columns [urun, kod, sonuc], rows [] (compute ve verify). Satırsızken `output_column`
`kod` (tabloda var) → INVALID_INPUT; bilinmeyen `code_column` → INVALID_INPUT.

## check-digit-zero
`1234567` → 60 → (10 − 0) mod 10 = 0 → `12345670` (`123456710` değil). `501234567890`: 0+9+24+7+18+5+12+3+6+1+0+5 =
90 → 0 → `5012345678900`. `0000000` → 0 → `00000000`.

## leading-zeros
`03600029145` (11) → 58 → `036000291452`; `003600029145` (12) → 58 → `0036000291452`; `0003600029145` (13) → 58 →
`00036000291452`; `00000003600029145` (17) → 58 → `000000036000291452`. Sıfırlar katkı vermez ve ağırlık sağdan
sayılır; aynı hane 2. Baştaki sıfırlar yazılır. Verify: `00000000` → toplam 0, hane 0 → valid;
`0036000291452` → valid.

## weight-from-right
`4000000` (7): 4 soldan 1., sağdan 7. konum → ağırlık 3 → 12 → 8 → `40000008`. `40000000000` (11): sağdan 11. → 3
→ 8. `400000000000` (12): sağdan 12. → ağırlık 1 → 4 → 6 → `4000000000006`. `4000000000000` (13): sağdan 13. → 3
→ 8. `40000000000000000` (17): sağdan 17. → 3 → 8.

## verify-mismatch
`9638507` + son hane 0…9: hesaplanan 4; yalnız `96385074` valid, diğer dokuzu invalid. Girdi geçerli kalır.

## ascii-digits-only
`１２３４５６７` (tam genişlik), `١٢٣٤٥٦٧` (Arap-Hint), `123456²` (üst simge), `1234567\\n`, `1234567 `,
`123-4567`, `(00)37610425002123456`, boş hücre → INVALID_INPUT. İlk satırlar geçerli, son satır hatalı olsa da
bütün girdi geçersizdir.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
G = lambda tablo, kip, kod="kod", cikti="sonuc": {  # noqa: E731
    "table": tablo, "code_column": kod, "mode": kip, "output_column": cikti}
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731
K = ["kod"]
KS = ["kod", "sonuc"]
TEK = lambda kodlar: [[k] for k in kodlar]  # noqa: E731
URUNLER = [["Cay 8li", "9638507"], ["Su 6x1.5L", "03600029145"], ["Kahve 250g", "400638133393"],
           ["Koli 12li", "1001234567890"], ["Palet", "37610425002123456"]]
DOGRULA = ["4006381333931", "4006381333932", "96385074", "036000291452", "10012345678902",
           "376104250021234569", "376104250021234568"]
VERI5 = ["1234567", "12345678901", "123456789012", "1234567890123", "12345678901234567"]
TAM5 = ["12345670", "123456789012", "1234567890128", "12345678901231", "123456789012345675"]
SIFIRLI = ["03600029145", "003600029145", "0003600029145", "00000003600029145", "0000000"]
DORT = ["4000000", "40000000000", "400000000000", "4000000000000", "40000000000000000"]
ON_ADAY = ["9638507" + str(h) for h in range(10)]


def GECERSIZ(kimlik, kodlar, kip, covers):
    return {"id": kimlik, "case": "invalid", "covers": covers, "oracle": "sozlesme", "input": G(T(K, TEK(kodlar)), kip)}


CL = ["compute-lengths"]
VL = ["verify-lengths"]
AD_ = ["ascii-digits-only"]
VEKTORLER = [
    {"id": "compute", "case": "typical", "covers": ["compute"], "oracle": "compute",
     "input": G(T(["urun", "gtin_veri"], URUNLER), "compute", "gtin_veri", "gtin"),
     "expected": SONUC(["urun", "gtin_veri", "gtin"],
                       EK(URUNLER, ["96385074", "036000291452", "4006381333931", "10012345678902",
                                    "376104250021234569"]))},
    {"id": "verify", "case": "typical", "covers": ["verify", "verify-mismatch"], "oracle": "verify",
     "input": G(T(K, TEK(DOGRULA)), "verify", cikti="durum"),
     "expected": SONUC(["kod", "durum"], EK(TEK(DOGRULA), ["valid", "invalid", "valid", "valid", "valid", "valid",
                                                           "invalid"]))},
    # sınırlar: compute uzunlukları
    {"id": "compute-lengths", "case": "boundary", "covers": ["check-digit-zero", "compute-lengths"],
     "oracle": "compute-lengths", "input": G(T(K, TEK(VERI5)), "compute"), "expected": SONUC(KS, EK(TEK(VERI5), TAM5))},
    GECERSIZ("compute-length-6", ["123456"], "compute", CL),
    GECERSIZ("compute-length-8", ["12345670"], "compute", CL),
    GECERSIZ("compute-length-10", ["1234567890"], "compute", CL),
    GECERSIZ("compute-length-14", ["12345678901231"], "compute", CL),
    GECERSIZ("compute-length-16", ["1234567890123456"], "compute", CL),
    GECERSIZ("compute-length-18", ["123456789012345675"], "compute", CL),
    # sınırlar: verify uzunlukları
    {"id": "verify-lengths", "case": "boundary", "covers": ["verify-lengths"], "oracle": "verify-lengths",
     "input": G(T(K, TEK(TAM5)), "verify"), "expected": SONUC(KS, EK(TEK(TAM5), ["valid"] * 5))},
    GECERSIZ("verify-length-7", ["1234567"], "verify", VL),
    GECERSIZ("verify-length-9", ["123456789"], "verify", VL),
    GECERSIZ("verify-length-11", ["12345678901"], "verify", VL),
    GECERSIZ("verify-length-15", ["123456789012345"], "verify", VL),
    GECERSIZ("verify-length-17", ["12345678901234567"], "verify", VL),
    GECERSIZ("verify-length-19", ["1234567890123456789"], "verify", VL),
    # sınırlar: satırsız
    {"id": "no-rows-compute", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": G(T(["urun", "kod"], []), "compute"), "expected": SONUC(["urun", "kod", "sonuc"], [])},
    {"id": "no-rows-verify", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": G(T(["urun", "kod"], []), "verify"), "expected": SONUC(["urun", "kod", "sonuc"], [])},
    {"id": "no-rows-output-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": G(T(["urun", "kod"], []), "compute", cikti="kod")},
    {"id": "no-rows-unknown-code-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": G(T(["urun", "kod"], []), "verify", kod="gtin")},
    {"id": "no-rows-bad-mode", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": G(T(["urun", "kod"], []), "check")},
    # uçlar
    {"id": "check-digit-zero", "case": "edge", "covers": ["check-digit-zero", "leading-zeros"],
     "oracle": "check-digit-zero", "input": G(T(K, TEK(["1234567", "501234567890", "0000000"])), "compute"),
     "expected": SONUC(KS, EK(TEK(["1234567", "501234567890", "0000000"]),
                              ["12345670", "5012345678900", "00000000"]))},
    {"id": "leading-zeros", "case": "edge", "covers": ["leading-zeros"], "oracle": "leading-zeros",
     "input": G(T(K, TEK(SIFIRLI)), "compute"),
     "expected": SONUC(KS, EK(TEK(SIFIRLI), ["036000291452", "0036000291452", "00036000291452",
                                             "000000036000291452", "00000000"]))},
    {"id": "leading-zeros-verify", "case": "edge", "covers": ["check-digit-zero", "leading-zeros"],
     "oracle": "leading-zeros", "input": G(T(K, TEK(["00000000", "0036000291452"])), "verify"),
     "expected": SONUC(KS, EK(TEK(["00000000", "0036000291452"]), ["valid", "valid"]))},
    {"id": "weight-from-right", "case": "edge", "covers": ["weight-from-right"], "oracle": "weight-from-right",
     "input": G(T(K, TEK(DORT)), "compute"),
     "expected": SONUC(KS, EK(TEK(DORT), ["40000008", "400000000008", "4000000000006", "40000000000008",
                                          "400000000000000008"]))},
    {"id": "verify-mismatch", "case": "edge", "covers": ["verify-mismatch"], "oracle": "verify-mismatch",
     "input": G(T(K, TEK(ON_ADAY)), "verify"),
     "expected": SONUC(KS, EK(TEK(ON_ADAY), ["valid" if h == 4 else "invalid" for h in range(10)]))},
    GECERSIZ("fullwidth-digits", ["１２３４５６７"], "compute", AD_),
    GECERSIZ("arabic-indic-digits", ["١٢٣٤٥٦٧"], "compute", AD_),
    GECERSIZ("superscript-digit", ["123456²"], "compute", AD_),
    GECERSIZ("trailing-newline", ["1234567\n"], "compute", AD_),
    GECERSIZ("trailing-space", ["96385074 "], "verify", AD_),
    GECERSIZ("hyphen", ["123-4567"], "compute", AD_),
    GECERSIZ("application-identifier", ["(00)376104250021234569"], "verify", AD_),
    GECERSIZ("empty-cell", ["1234567", ""], "compute", AD_),
    # önkoşullar ve şema
    {"id": "output-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(["urun", "kod", "sonuc"], [["A", "1234567", "x"]]), "compute")},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(["urun", "kod"], [["A", "1234567"], ["B"]]), "compute")},
    {"id": "missing-mode", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": T(K, [["1234567"]]), "code_column": "kod", "output_column": "sonuc"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**G(T(K, [["1234567"]]), "compute"), "key_type": "GTIN-8"}},
]
