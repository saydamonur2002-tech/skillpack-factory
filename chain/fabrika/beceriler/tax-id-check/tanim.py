from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "tax-id-check"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Check the 10-digit format and the check digit of Turkish tax identification numbers (VKN) in a shared "
            "table column and append the digits and a true/false result. Use it for VKN format checks.")
GOVDE = (
    "Her satırda Türkiye vergi kimlik numarası (VKN) hücresinin 10 haneli biçimini ve kontrol hanesini doğrular ve "
    "sonucu `digits_column` sonra `valid_column` adlarıyla bu sırayla tablonun sonuna ekler. Satır sayısı, sırası, "
    "girdi sütunları ve hücreleri değişmez. Beceri yalnız biçim ve kontrol hanesi aritmetiğini denetler; numaranın "
    "GİB kayıtlarında bulunması, etkinliği, unvanla eşleşmesi ve T.C. kimlik numarası (11 hane) kapsam dışıdır. "
    "Kontrol hanesi tutan bir numara gerçek bir mükellefe ait olmayabilir. Vergi ya da hukuki görüş vermez.\n\n"
    "Girdi: `table`, `number_column`, `digits_column`, `valid_column`; hepsi zorunlu, başka alan yok. Üç ad JSON "
    "metnidir; boş ya da yalnız boşluk karakterlerinden (Python `str.isspace()` anlamında) oluşan ad geçersizdir. "
    "Adlar birebir, harf duyarlı karşılaştırılır, kırpılmaz. `number_column` tabloda vardır; `digits_column` ve "
    "`valid_column` tabloda yoktur ve birbirinden farklıdır.\n\n"
    "- Hücre biçimi tam olarak `^[0-9]{10}$`: tam 10 ASCII rakam, başka karakter yok. Boş hücre, 9 ya da 11 ve "
    "daha çok hane, ara ayıraç, baştaki/sondaki boşluk ya da satır sonu (sondaki tek `\\n` dahil), harf, ASCII "
    "dışı rakam biçim bozukluğudur; kırpma ya da ayıraç atma yapılmaz. Biçim bozuksa `digits_column` = `\"\"`, "
    "`valid_column` = `\"false\"`. Baştaki sıfır geçerlidir; numara sayıya çevrilmez.\n"
    "- Biçim doğruysa rakamlar soldan d1 … d10. i = 1 … 9 için t = (di + 10 − i) mod 10; t = 9 ise katkı 9, "
    "değilse katkı = (t × 2^(10 − i)) mod 9. S = dokuz katkının toplamı; k = (10 − (S mod 10)) mod 10. k = d10 "
    "ise `\"true\"`, değilse `\"false\"`; her iki durumda `digits_column` hücrenin kendisidir. Yalnız tam sayı "
    "aritmetiği.\n"
    "- Geçersiz numara satır hatası değildir. `number_column` dışındaki sütunlar denetlenmez; aynı numara birden "
    "çok satırda bulunabilir, her satır ayrı değerlendirilir.\n\n"
    "Önkoşullar: ortak tablo kuralı (sütun adları boş olmayan, farklı metinler; her satır başlık genişliğinde; her "
    "hücre, bütün sütunlarda, JSON metni). Satırsız tablo: iki sütun adı eklenir, `rows` boş kalır.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "number_column", "digits_column", "valid_column"],
    "description": "Mükellef tablosu, VKN sütununun adı ve eklenecek rakam ile doğrulama sütunlarının adları.",
    "properties": {
        "table": TABLO, "number_column": SUTUN_ADI, "digits_column": SUTUN_ADI, "valid_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["malformed-cell", "valid-check-digit", "wrong-check-digit"]
SINIRLAR = ["check-digit-range", "digit-count", "no-rows", "t-nine-branch", "t-zero-branch", "whitespace-names"]
UCLAR = ["ascii-digits", "case-sensitive-names", "column-order", "duplicate-numbers", "leading-zeros", "no-trim",
         "separator-variants"]
KAPSAM = {
    "valid-check-digit": "Kontrol hanesi tutan numaralar `true`; rakam sütunu hücrenin kendisi.",
    "wrong-check-digit": "Kontrol hanesi tutmayan numaralar `false`, rakam sütunu yine hücrenin kendisi; doğru "
                         "haneden bir eksik ve bir fazla son hane dahil.",
    "malformed-cell": "Eksik hane, baş/son boşluk, harf, ara boşluk, boş hücre, işaret, üs yazımı: satır hatası "
                      "değil, `\"\"` ve `\"false\"`.",
    "digit-count": "9 hane ve 11 hane biçim bozuk, 10 hane değerlendirilir; 1 hane de bozuk.",
    "check-digit-range": "Kontrol hanesi k'nin 0–9 arasındaki her değeri; S mod 10 = 0 iken k = 0; k 9 iken son "
                         "hane 0 ve k 0 iken son hane 9 `false`.",
    "t-nine-branch": "Dokuz konumun hepsinde t = 9 (`012345678`): katkı 9, S = 81, k = 9; katkı 0 sayılsaydı "
                     "k 0 olurdu.",
    "t-zero-branch": "Dokuz konumun hepsinde t = 0 (`123456789`): katkı 0, S = 0, k = 0.",
    "no-rows": "Satırsız tablo: iki sütun adı eklenir; ad koşulları satır olmasa da denetlenir.",
    "whitespace-names": "`\" \"`, sekme, U+00A0, U+3000, U+001F (hepsi `str.isspace()` doğru) ve `\"\"` ad "
                        "INVALID_INPUT; U+200B (`str.isspace()` yanlış), baştaki boşluklu `\" vkn\"` ve sondaki "
                        "boşluklu `\"gecerli \"` geçerli ad.",
    "ascii-digits": "Arap-Hint, Doğu Arap-Hint, Devanagari, tam genişlikli rakam ve üst simge `²`: biçim bozuk.",
    "no-trim": "Baştaki boşluk ya da sekme, sondaki boşluk, `\\n`, `\\r`, U+00A0: kırpılmaz, biçim bozuk.",
    "separator-variants": "Nokta, tire, bölü, alt çizgi, virgül ayıraçlı yazımlar biçim bozuk.",
    "leading-zeros": "`0000000001`, `0000000050`, `0100000007` geçerli; rakam sütununda baştaki sıfırlar korunur.",
    "duplicate-numbers": "Aynı numara üç ve iki satırda: her satır ayrı değerlendirilir, mükerrerlik "
                         "işaretlenmez.",
    "column-order": "VKN sütunu ilk sütun; diğer sütunlar denetlenmez; `digits_column` (`z_rakam`) sonra "
                    "`valid_column` (`a_gecerli`) ad sırasından bağımsız olarak en sona.",
    "case-sensitive-names": "`VKN` ile `vkn`, `Rakamlar` ile `rakamlar` ayrı adlardır; `VKN` sütunu "
                            "denetlenmez.",
}
ORNEK_GECERLI = "mixed-table"
ORNEK_GECERSIZ = "number-column-absent"
OGRETI = ("VKN'nin ilk dokuz hanesinin her biri konumuna göre kaydırılır (t = (d + 10 − i) mod 10), 2'nin kuvvetiyle "
          "çarpılıp 9'a göre indirgenir; t = 9 ise katkı 0 değil 9'dur. Katkıların toplamını 10'a tamamlayan son hane "
          "kontrol hanesidir. Biçimi bozuk hücre bir bulgudur: rakam sütunu boş, sonuç `false` yazılır; girdiyi "
          "yalnız ad ve tablo kuralları geçersiz kılar.")
KAYNAK = ("Kural: kamuya açık, yaygın olarak yayımlanmış VKN kontrol hanesi yöntemi (ilk dokuz haneden konum "
          "ağırlıklı mod 10 / mod 9 hesabı), sözleşmedeki kendi sözlerimizle yazılmış tanımıyla; yapı için OECD "
          "otomatik bilgi değişimi portalındaki Türkiye TIN bilgi notu. GİB kodu ya da metni alınmadı. Beklenen "
          "sonuçlar beceri koşusundan önce elle, her numara için konum konum t ve katkı yazılarak hesaplandı "
          "(t × 2^(10 − i) mod 9 rakamlar toplamıyla bulundu); yalnız aritmetik denetimi için ayrı bir küçük tam "
          "sayı hesabıyla karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Biçimi doğru (tam 10 ASCII rakam) her hücrede i = 1 … 9 için t = (di + 10 − i) mod 10; t = 9 ise
katkı 9, değilse katkı = (t × 2^(10 − i)) mod 9. 2^(10 − i) sırayla 512, 256, 128, 64, 32, 16, 8, 4, 2; çarpımın 9'a
göre kalanı rakamlar toplamıyla bulundu (ör. 7 × 64 = 448 → 4 + 4 + 8 = 16 → 7). S = katkı toplamı,
k = (10 − S mod 10) mod 10; k = d10 ise `true`. Biçimi bozuk hücrede rakam `""`, sonuç `false`. Çıktıda girdi
sütunları ve hücreleri aynen, sonra `digits_column`, sonra `valid_column`.

İlk dokuz hane → t (i = 1 … 9) / katkı / S / k:
- 100000000: t 0 8 7 6 5 4 3 2 1 / katkı 0 5 5 6 7 1 6 8 2 / S 40 / k 0
- 010000000: t 9 9 7 6 5 4 3 2 1 / katkı 9 9 5 6 7 1 6 8 2 / S 53 / k 7
- 202020202: t 1 8 9 6 7 4 5 2 3 / katkı 8 5 9 6 8 1 4 8 6 / S 55 / k 5
- 314159265: t 2 9 1 7 0 3 5 8 6 / katkı 7 9 2 7 0 3 4 5 3 / S 40 / k 0
- 271828182: t 1 5 8 4 7 2 4 0 3 / katkı 8 2 7 4 8 5 5 0 6 / S 45 / k 5
- 777777777: t 6 5 4 3 2 1 0 9 8 / katkı 3 2 8 3 1 7 0 9 7 / S 40 / k 0
- 987654321: t 8 6 4 2 0 8 6 4 2 / katkı 1 6 8 2 0 2 3 7 4 / S 33 / k 7
- 999999999: t 8 7 6 5 4 3 2 1 0 / katkı 1 1 3 5 2 3 7 4 0 / S 26 / k 4
- 616161616: t 5 9 3 7 1 5 9 3 7 / katkı 4 9 6 7 5 8 9 3 5 / S 56 / k 4
- 424242424: t 3 0 1 8 9 6 7 4 5 / katkı 6 0 2 8 9 6 2 7 1 / S 41 / k 9
- 135791357: t 0 1 2 3 4 5 6 7 8 / katkı 0 4 4 3 2 8 3 1 7 / S 32 / k 8
- 012345678: t 9 9 9 9 9 9 9 9 9 / katkı 9 9 9 9 9 9 9 9 9 / S 81 / k 9
- 123456789: t 0 0 0 0 0 0 0 0 0 / katkı 0 0 0 0 0 0 0 0 0 / S 0 / k 0
- 00000000x (ilk sekiz sıfır): i = 1 … 8 için t 9 8 7 6 5 4 3 2 / katkı 9 5 5 6 7 1 6 8, toplam 47. i = 9'da
  t = (x + 1) mod 10, ağırlık 2:
  x 0: t 1 → 2, S 49, k 1 | x 1: t 2 → 4, S 51, k 9 | x 2: t 3 → 6, S 53, k 7 | x 3: t 4 → 8, S 55, k 5 |
  x 4: t 5 → 10 mod 9 = 1, S 48, k 2 | x 5: t 6 → 12 mod 9 = 3, S 50, k 0 | x 6: t 7 → 14 mod 9 = 5, S 52, k 8 |
  x 7: t 8 → 16 mod 9 = 7, S 54, k 6 | x 8: t 9 → 9, S 56, k 4 | x 9: t 0 → 0, S 47, k 3.

Notlar ve yorumlar (sözleşmeden çıkarılan, yeni kural değil):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- Ad koşulları (`number_column` tabloda var, diğer ikisi yok ve farklı, yalnız boşluk değil) satır sayısına bağlı
  yazılmadığı için satırsız tabloda da uygulandı (`no-rows-*` geçersiz vektörleri).
- `number_column` ile aynı `digits_column` "tabloda yoktur" maddesine aykırıdır (`digits-equals-number`).
- Tabloda `" "` ya da sekme adlı sütun ortak tablo kuralına uyar (boş değil); `number_column` bu ada verilince
  girdiyi geçersiz kılan, istek alanındaki yalnız boşluk adı kuralıdır (`name-space-in-table`).
- Sözleşme, hiçbir alanın göstermediği, tablodaki yalnız boşluktan oluşan bir sütun adının kendi başına geçerli
  olup olmadığını ayrıca söylemiyor; bunu tek başına sınayan vektör yazılmadı.
- Bu becerinin girdisinde tam sayı alanı yoktur; vectors.json JCS ile yazıldığından `2.0` gibi bir değer `2`
  olurdu, bu yüzden böyle bir geçersiz vektör yazılmadı. Metin olmayan numara hücresi için JSON tam sayısı
  `1000000000` kullanıldı; JCS onu değiştirmez ve metin olmadığından geçersiz kalır.
- Sır taraması için örnek numaralar kalıplı rakamlarla kuruldu; 16 haneli dizi, `05` ile başlayan dizi ve T.C.
  kimlik numarası sağlamasını tutan 11 haneli dizi kullanılmadı.

## mixed-table
Sözleşme Örnek 1. columns [kayit, vkn]. a 1000000000: k 0 = 0 → true. b 0100000007: k 7 = 7 → true.
c 2020202025: k 5 = 5 → true. d 2020202020: k 5 ≠ 0 → false. Rakam sütunu her satırda hücrenin kendisi.

## valid-check-digit
a1 3141592650 (k 0), a2 2718281825 (k 5), a3 7777777770 (k 0), a4 9876543217 (k 7), a5 9999999994 (k 4),
a6 6161616164 (k 4), a7 4242424249 (k 9), a8 1357913578 (k 8) → hepsi true.

## wrong-check-digit
b1 3141592653 (k 0 ≠ 3), b2 2718281828 (k 5 ≠ 8), b3 7777777777 (k 0 ≠ 7), b4 9876543210 (k 7 ≠ 0),
b5 9999999999 (k 4 ≠ 9), b6 4242424242 (k 9 ≠ 2), b7 0100000006 ve b8 0100000008 (k 7'nin bir altı ve bir üstü) →
hepsi false; rakam sütunu hücrenin kendisi.

## malformed-cell
Sözleşme Örnek 2: `202020202` (9 hane), ` 1000000000`, `1000000000 `, `100000000A`, `1000 000 000`, `""`; ek olarak
`abcdefghij`, `+100000000` (işaret, 10 karakter), `1e9` → hepsi `""`, false.

## digit-count
`100000000` (9), `123456789` (9), `10000000000` (11), `12345678900` (11; ilk 10 hane geçerli `1234567890`),
`01000000070` (11; ilk 10 hane geçerli `0100000007`), `0` (1) → `""`, false. `1000000000` ve `1234567890` (10) →
true.

## check-digit-range
x = 0 … 9 için 00000000x ve k: 0000000001, 0000000019, 0000000027, 0000000035, 0000000042, 0000000050 (S 50,
S mod 10 = 0 → k 0), 0000000068, 0000000076, 0000000084, 0000000093 → hepsi true. 0000000010 (k 9 ≠ 0) ve
0000000059 (k 0 ≠ 9) → false.

## t-nine-branch
012345678: dokuz konumda t = 9, katkı 9 × 9 = 81, k 9 → `0123456789` true; `0123456780` ve `0123456788` false.
`0100000007` (i = 1, 2'de t = 9) true. `0000000084` (i = 1 ve 9'da t = 9) true.

## t-zero-branch
123456789: dokuz konumda t = 0, S 0, k 0 → `1234567890` true; `1234567899` false. `1000000000` (i = 1'de t = 0)
true. `1357913578` (i = 1'de t = 0) true.

## no-rows
columns [kayit, vkn], rows [] → columns [kayit, vkn, rakamlar, gecerli], rows []. Satırsızken digits_column `vkn`
(tabloda var), number_column `VKN` (tabloda yok), valid_column `" "` → INVALID_INPUT.

## whitespace-names
Geçerli: columns [kayit, " vkn"]; number_column `" vkn"` (baştaki boşluk, yalnız boşluk değil), digits_column
U+200B (`str.isspace()` yanlış), valid_column `"gecerli "`. a 1000000000 → true; b 1000000001 (k 0 ≠ 1) → false.
Geçersiz: `""`, `" "`, sekme (tabloda sekme adlı sütun varken), U+00A0, U+3000, U+001F.

## ascii-digits
`١٠٠٠٠٠٠٠٠٠` (U+0661, U+0660), `۱۰۰۰۰۰۰۰۰۰` (U+06F1, U+06F0), `१०००००००००` (U+0967, U+0966),
`１０００００００００` (U+FF11, U+FF10), `100000000０` (son hane U+FF10), `²020202025` (U+00B2) → `""`, false.
`1000000000` → true.

## no-trim
` 1000000000`, `1000000000 `, `1000000000\\n`, `\\t1000000000`, `1000000000` + U+00A0, `1000000000\\r` → `""`,
false. `1000000000` → true.

## separator-variants
`1.000.000.000`, `1000-000000`, `2020/202025`, `2020_202025`, `1000,000000` → `""`, false. `2020202025` → true.

## leading-zeros
0000000001 (k 1) true; 0000000000 (k 1 ≠ 0) false; 0000000050 (k 0) true; 0100000007 (k 7) true; 0000000093
(k 3) true; 0000000039 (k 3 ≠ 9) false. Rakam sütununa hücre baştaki sıfırlarıyla yazılır.

## duplicate-numbers
a, b, d 2020202025 → true (her biri ayrı); c, e 2020202020 → false. Mükerrerlik işaretlenmez.

## column-order
columns [vkn, unvan, il, not]; digits_column `z_rakam`, valid_column `a_gecerli` → sütunlar [vkn, unvan, il, not,
z_rakam, a_gecerli] (ad sırasına göre değil, sözleşme sırasıyla). 3141592650 → true; 3141592653 → false;
0100000007 → true. Diğer hücreler (`""`, `١`, `1000000000 `, `null` metni, `true` metni) denetlenmez, aynen kalır.

## case-sensitive-names
columns [VKN, vkn, Rakamlar]; number_column `vkn`, digits_column `rakamlar`, valid_column `Gecerli`. Satır 1 vkn
2020202020 → false (VKN hücresi 1000000000 dikkate alınmaz). Satır 2 vkn 2020202025 → true (VKN hücresi
2020202020 dikkate alınmaz).
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
B = lambda tablo, numara="vkn", rakam="rakamlar", gecerli="gecerli": {  # noqa: E731
    "table": tablo, "number_column": numara, "digits_column": rakam, "valid_column": gecerli}
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
KV = ["kayit", "vkn"]
KVRG = ["kayit", "vkn", "rakamlar", "gecerli"]


def SATIR(hucreler):
    """Kayıt adlı satırlar: [[r1, h1], [r2, h2], ...]."""
    return [[f"r{i}", h] for i, h in enumerate(hucreler, 1)]


def EK(satirlar, sonuclar):
    """Her satırın sonuna (rakam, geçerli) ekler; sonuç True/False ya da None (biçim bozuk)."""
    cikti = []
    for s, r in zip(satirlar, sonuclar):
        if r is None:
            cikti.append(s + ["", "false"])
        else:
            cikti.append(s + [s[1], "true" if r else "false"])
    return cikti


ORNEK1 = [["a", "1000000000"], ["b", "0100000007"], ["c", "2020202025"], ["d", "2020202020"]]
GECERLI = [["a1", "3141592650"], ["a2", "2718281825"], ["a3", "7777777770"], ["a4", "9876543217"],
           ["a5", "9999999994"], ["a6", "6161616164"], ["a7", "4242424249"], ["a8", "1357913578"]]
YANLIS = [["b1", "3141592653"], ["b2", "2718281828"], ["b3", "7777777777"], ["b4", "9876543210"],
          ["b5", "9999999999"], ["b6", "4242424242"], ["b7", "0100000006"], ["b8", "0100000008"]]
BOZUK = [["e", "202020202"], ["f", " 1000000000"], ["g", "1000000000 "], ["h", "100000000A"], ["i", "1000 000 000"],
         ["j", ""], ["k", "abcdefghij"], ["l", "+100000000"], ["m", "1e9"]]
HANE = SATIR(["100000000", "1000000000", "123456789", "1234567890", "10000000000", "12345678900", "01000000070",
              "0"])
ARALIK = SATIR(["0000000001", "0000000019", "0000000027", "0000000035", "0000000042", "0000000050", "0000000068",
                "0000000076", "0000000084", "0000000093", "0000000010", "0000000059"])
DOKUZ = SATIR(["0123456789", "0123456780", "0123456788", "0100000007", "0000000084"])
SIFIR = SATIR(["1234567890", "1234567899", "1000000000", "1357913578"])
ASCII = SATIR(["\u0661" + "\u0660" * 9, "\u06f1" + "\u06f0" * 9, "\u0967" + "\u0966" * 9, "\uff11" + "\uff10" * 9,
               "100000000\uff10", "\u00b2020202025", "1000000000"])
KIRPMA = SATIR([" 1000000000", "1000000000 ", "1000000000\n", "\t1000000000", "1000000000\u00a0", "1000000000\r",
                "1000000000"])
AYIRAC = SATIR(["1.000.000.000", "1000-000000", "2020/202025", "2020_202025", "1000,000000", "2020202025"])
SIFIRLAR = SATIR(["0000000001", "0000000000", "0000000050", "0100000007", "0000000093", "0000000039"])
MUKERRER = [["a", "2020202025"], ["b", "2020202025"], ["c", "2020202020"], ["d", "2020202025"], ["e", "2020202020"]]
SIRA = [["3141592650", "Örnek A.Ş.", "İstanbul", ""], ["3141592653", "", "\u0661", "1000000000 "],
        ["0100000007", "x", "null", "true"]]
HARF = [["1000000000", "2020202020", "x"], ["2020202020", "2020202025", "y"]]
BOSLUK = [["a", "1000000000"], ["b", "1000000001"]]
TEK = T(KV, [["a", "1000000000"]])

VEKTORLER = [
    # bölümler
    {"id": "mixed-table", "case": "typical", "covers": ["valid-check-digit", "wrong-check-digit"],
     "oracle": "mixed-table", "input": B(T(KV, ORNEK1)),
     "expected": SONUC(KVRG, EK(ORNEK1, [True, True, True, False]))},
    {"id": "valid-numbers", "case": "typical", "covers": ["valid-check-digit"], "oracle": "valid-check-digit",
     "input": B(T(KV, GECERLI)), "expected": SONUC(KVRG, EK(GECERLI, [True] * 8))},
    {"id": "wrong-numbers", "case": "typical", "covers": ["wrong-check-digit"], "oracle": "wrong-check-digit",
     "input": B(T(KV, YANLIS)), "expected": SONUC(KVRG, EK(YANLIS, [False] * 8))},
    {"id": "malformed-cells", "case": "typical", "covers": ["malformed-cell"], "oracle": "malformed-cell",
     "input": B(T(KV, BOZUK)), "expected": SONUC(KVRG, EK(BOZUK, [None] * 9))},
    # sınırlar
    {"id": "digit-count", "case": "boundary", "covers": ["digit-count", "malformed-cell"], "oracle": "digit-count",
     "input": B(T(KV, HANE)),
     "expected": SONUC(KVRG, EK(HANE, [None, True, None, True, None, None, None, None]))},
    {"id": "check-digit-range", "case": "boundary", "covers": ["check-digit-range", "leading-zeros"],
     "oracle": "check-digit-range", "input": B(T(KV, ARALIK)),
     "expected": SONUC(KVRG, EK(ARALIK, [True] * 10 + [False, False]))},
    {"id": "t-nine-branch", "case": "boundary", "covers": ["t-nine-branch"], "oracle": "t-nine-branch",
     "input": B(T(KV, DOKUZ)), "expected": SONUC(KVRG, EK(DOKUZ, [True, False, False, True, True]))},
    {"id": "t-zero-branch", "case": "boundary", "covers": ["t-zero-branch"], "oracle": "t-zero-branch",
     "input": B(T(KV, SIFIR)), "expected": SONUC(KVRG, EK(SIFIR, [True, False, True, True]))},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(KV, [])), "expected": SONUC(KVRG, [])},
    {"id": "whitespace-adjacent-names", "case": "boundary", "covers": ["whitespace-names"],
     "oracle": "whitespace-names",
     "input": B(T(["kayit", " vkn"], BOSLUK), " vkn", "\u200b", "gecerli "),
     "expected": SONUC(["kayit", " vkn", "\u200b", "gecerli "], EK(BOSLUK, [True, False]))},
    # uçlar
    {"id": "ascii-digits", "case": "edge", "covers": ["ascii-digits"], "oracle": "ascii-digits",
     "input": B(T(KV, ASCII)), "expected": SONUC(KVRG, EK(ASCII, [None] * 6 + [True]))},
    {"id": "no-trim", "case": "edge", "covers": ["no-trim"], "oracle": "no-trim",
     "input": B(T(KV, KIRPMA)), "expected": SONUC(KVRG, EK(KIRPMA, [None] * 6 + [True]))},
    {"id": "separator-variants", "case": "edge", "covers": ["separator-variants"], "oracle": "separator-variants",
     "input": B(T(KV, AYIRAC)), "expected": SONUC(KVRG, EK(AYIRAC, [None] * 5 + [True]))},
    {"id": "leading-zeros", "case": "edge", "covers": ["leading-zeros"], "oracle": "leading-zeros",
     "input": B(T(KV, SIFIRLAR)),
     "expected": SONUC(KVRG, EK(SIFIRLAR, [True, False, True, True, True, False]))},
    {"id": "duplicate-numbers", "case": "edge", "covers": ["duplicate-numbers"], "oracle": "duplicate-numbers",
     "input": B(T(KV, MUKERRER)), "expected": SONUC(KVRG, EK(MUKERRER, [True, True, False, True, False]))},
    {"id": "column-order", "case": "edge", "covers": ["column-order"], "oracle": "column-order",
     "input": B(T(["vkn", "unvan", "il", "not"], SIRA), "vkn", "z_rakam", "a_gecerli"),
     "expected": SONUC(["vkn", "unvan", "il", "not", "z_rakam", "a_gecerli"],
                       [s + [s[0], g] for s, g in zip(SIRA, ["true", "false", "true"])])},
    {"id": "case-sensitive-names", "case": "edge", "covers": ["case-sensitive-names"],
     "oracle": "case-sensitive-names",
     "input": B(T(["VKN", "vkn", "Rakamlar"], HARF), "vkn", "rakamlar", "Gecerli"),
     "expected": SONUC(["VKN", "vkn", "Rakamlar", "rakamlar", "Gecerli"],
                       [HARF[0] + ["2020202020", "false"], HARF[1] + ["2020202025", "true"]])},
    # önkoşullar ve şema
    {"id": "number-column-absent", "case": "invalid", "covers": ["case-sensitive-names"], "oracle": "sozlesme",
     "input": B(TEK, "VKN")},
    {"id": "number-column-untrimmed", "case": "invalid", "oracle": "sozlesme", "input": B(TEK, "vkn ")},
    {"id": "digits-column-exists", "case": "invalid", "oracle": "sozlesme", "input": B(TEK, "vkn", "kayit")},
    {"id": "valid-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(TEK, "vkn", "rakamlar", "kayit")},
    {"id": "digits-equals-valid", "case": "invalid", "oracle": "sozlesme", "input": B(TEK, "vkn", "sonuc", "sonuc")},
    {"id": "digits-equals-number", "case": "invalid", "oracle": "sozlesme", "input": B(TEK, "vkn", "vkn")},
    {"id": "name-empty", "case": "invalid", "covers": ["whitespace-names"], "oracle": "sozlesme",
     "input": B(TEK, "vkn", "", "gecerli")},
    {"id": "name-space", "case": "invalid", "covers": ["whitespace-names"], "oracle": "sozlesme",
     "input": B(TEK, "vkn", " ", "gecerli")},
    {"id": "name-space-in-table", "case": "invalid", "covers": ["whitespace-names"], "oracle": "sozlesme",
     "input": B(T(["kayit", "\t"], [["a", "1000000000"]]), "\t")},
    {"id": "name-nbsp", "case": "invalid", "covers": ["whitespace-names"], "oracle": "sozlesme",
     "input": B(TEK, "vkn", "rakamlar", "\u00a0")},
    {"id": "name-ideographic-space", "case": "invalid", "covers": ["whitespace-names"], "oracle": "sozlesme",
     "input": B(TEK, "vkn", "\u3000", "gecerli")},
    {"id": "name-unit-separator", "case": "invalid", "covers": ["whitespace-names"], "oracle": "sozlesme",
     "input": B(TEK, "vkn", "rakamlar", "\u001f")},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": TEK, "number_column": "vkn", "digits_column": "rakamlar"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**B(TEK), "strict": "true"}},
    {"id": "number-cell-json-number", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(KV, [["a", "1000000000"], ["b", 1000000000]]))},
    {"id": "number-cell-null", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(KV, [["a", None], ["b", "1000000000"]]))},
    {"id": "other-cell-number", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(KV, [[7, "1000000000"]]))},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(KV, [["a", "1000000000"], ["b"]]))},
    {"id": "duplicate-table-columns", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["vkn", "vkn"], [["1000000000", "1000000000"]]))},
    {"id": "no-rows-digits-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(KV, []), "vkn", "vkn")},
    {"id": "no-rows-number-absent", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(KV, []), "VKN")},
    {"id": "no-rows-space-name", "case": "invalid", "covers": ["no-rows", "whitespace-names"], "oracle": "sozlesme",
     "input": B(T(KV, []), "vkn", "rakamlar", " ")},
]
