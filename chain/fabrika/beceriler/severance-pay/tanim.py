from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "severance-pay"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute severance pay per employee row from service days, last gross monthly wage, an optional wage "
            "ceiling, a minimum-days threshold, a 360 or 365 day year and a stamp duty rate, exactly, and append "
            "eligibility, base wage, gross, stamp and net as five new columns of the shared table.")
GOVDE = (
    "Her satırda (bir çalışan) hizmet günü g, son brüt ücret Ü ve istekte verilen tavan, asgari hizmet günü, yıl "
    "gün tabanı Y ve damga oranından kıdem tazminatı hakkını, esas ücreti, brüt tazminatı, damga vergisini ve net "
    "tazminatı hesaplar; `eligible_column`, `capped_wage_column`, `gross_column`, `stamp_column`, `net_column` "
    "adlı beş yeni sütunu bu sırayla tablonun sonuna ekler. Girdi sütunları, hücreleri ve satır sırası değişmez.\n\n"
    "Girdi: `table`, `id_column`, `days_column`, `wage_column`, `ceiling` (ondalık metin ≥ 0 ya da `null`; anahtar "
    "her zaman yazılır), `min_days` (0–3650 JSON tam sayısı), `days_per_year` (yalnız `360` ya da `365`), "
    "`stamp_rate` (ondalık metin, 0 ≤ oran ≤ 1), beş yeni sütun adı ve `decimals` (0–8 JSON tam sayısı); bütün "
    "alanlar zorunludur, başka alan yoktur. İstek alanları ve adlar satır olmasa da doğrulanır.\n\n"
    "- Bir yıllık hizmet için bir aylık ücret; yıl kesri g / Y oranıyla, tam yıl ve artık gün ayrımı ya da "
    "yuvarlaması olmadan. Ücret kullanıcının verdiği aylık giydirilmiş brüt ücrettir; ek ödeme katılmaz, ortalama "
    "alınmaz. Tavan, eşik, gün tabanı ve oran istekten gelir; beceride ülke ya da dönem değeri yoktur. Gelir "
    "vergisi hesaplanmaz.\n"
    "- Hak: g ≥ `min_days` ise `\"true\"`, değilse `\"false\"`. Hak varsa E = min(Ü, tavan) (tavan `null` ise "
    "E = Ü), yazılan esas ücret y(E); BT = y(E × g / Y), kesin E'den; DV = y(BT × oran), yuvarlanmış BT'den; "
    "NT = BT − DV, kesin, ayrıca yuvarlanmaz. g = 0 hak kazanırsa BT = DV = NT = 0, esas ücret yine yazılır. "
    "Hak yoksa dört sayısal sütun 0'dır.\n"
    "- y(x): `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa). Sayısal yeni değerler her zaman "
    "tam `decimals` basamakla yazılır (`decimals` 0 ise nokta yok); negatif sıfır yazılmaz. Bütün aritmetik kesin "
    "kesirle yapılır.\n\n"
    "Önkoşullar: ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır; boşluk, `+`, "
    "virgül, yüzde ve üs gösterimi geçersiz). Gün hücresi `^(0|[1-9][0-9]{0,4})$` ve 0 ≤ g ≤ 36600; ücret "
    "hücresi ondalık metin ve Ü ≥ 0, hak kazanmayan satırlarda da. Kimlik hücresi boş olamaz, kırpılmaz, harf "
    "duyarlıdır ve satırlar arasında benzersizdir; hesaba katılmaz. Adlar boş olmayan dizgidir, birebir eşleşir; "
    "girdi sütunları tabloda vardır ve birbirinden farklıdır; yeni sütunlar tabloda yoktur ve birbirinden "
    "farklıdır. Adı geçmeyen sütunların hücreleri denetlenmez, aynen kopyalanır. Yazılacak bir değer ≥ 10^32 ise "
    "bütün girdi geçersizdir. Kurala uymayan tek bir alan ya da hücre bütün girdiyi INVALID_INPUT yapar. Satırsız "
    "tablo: beş sütun adı eklenir, `rows` boş.\n\n"
    "Kapsam dışı: fesih nedeninin ve hak koşullarının hukuki değerlendirmesi, ihbar tazminatı, gecikme faizi, "
    "aralıklı çalışmanın birleştirilmesi, tarihlerden gün sayımı, SGK ve işveren maliyeti. `hak` sütunu yalnız "
    "gün eşiğinin aritmetik sonucudur; beceri hukuki, vergi ya da SGK görüşü vermez.")
_ONDALIK = {"type": "string", "pattern": ONDALIK}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "id_column", "days_column", "wage_column", "ceiling", "min_days", "days_per_year",
                 "stamp_rate", "eligible_column", "capped_wage_column", "gross_column", "stamp_column",
                 "net_column", "decimals"],
    "description": "Çalışan tablosu, kimlik, hizmet günü ve son brüt ücret sütunları, tavan (ya da null), asgari "
                   "hizmet günü, yıl gün tabanı, damga oranı, beş yeni sütun adı ve kesir basamağı.",
    "properties": {
        "table": TABLO, "id_column": SUTUN_ADI, "days_column": SUTUN_ADI, "wage_column": SUTUN_ADI,
        "ceiling": {"type": ["string", "null"], "pattern": ONDALIK},
        "min_days": {"type": "integer", "minimum": 0, "maximum": 3650},
        "days_per_year": {"type": "integer", "enum": [360, 365]},
        "stamp_rate": _ONDALIK,
        "eligible_column": SUTUN_ADI, "capped_wage_column": SUTUN_ADI, "gross_column": SUTUN_ADI,
        "stamp_column": SUTUN_ADI, "net_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["base-360", "base-365", "ceiling-null", "ceiling-set"]
SINIRLAR = ["ceiling-equal", "ceiling-zero", "days-range", "decimals-range", "fraction-digits-max",
            "integer-digits-max", "min-days-range", "min-days-threshold", "no-rows", "non-negative-wage",
            "stamp-rate-range"]
UCLAR = ["equal-decimal-forms", "exact-base", "exact-ids", "exact-names", "half-up-tie", "ineligible-zeros",
         "negative-zero", "rounded-chain", "unnamed-columns", "zero-days"]
KAPSAM = {
    "base-360": "Yıl gün tabanı 360: yıl kesri g / 360 (sözleşme Örnek 2 ve tavanlı 360 tabanı).",
    "base-365": "Yıl gün tabanı 365: yıl kesri g / 365 (sözleşme Örnek 1 ve tavansız 365 tabanı).",
    "ceiling-null": "`ceiling` `null`: esas ücret son brüt ücrettir.",
    "ceiling-set": "`ceiling` verili: esas ücret min(ücret, tavan); tavanı aşan ücret tavana iner.",
    "ceiling-equal": "Ücret tavana eşit, 0.00000001 üstü (tavana iner) ve 0.00000001 altı (olduğu gibi kalır).",
    "ceiling-zero": "Tavan `0` geçerli (esas ücret 0); `-0.00000001` INVALID_INPUT.",
    "days-range": "Gün `0`, `3650` ve `36600` geçerli; `36601` ve `-0` INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı ücret ve tavan kesin işlenir; 9 kesir basamaklı ücret INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı esas, brüt ve net geçerli; çarpımla ya da `half_up` yuvarlamayla 10^32 "
                          "INVALID_INPUT.",
    "min-days-range": "`min_days` 0 ve 3650 geçerli; 3651 ve -1 INVALID_INPUT.",
    "min-days-threshold": "g = `min_days` hak kazanır, bir gün eksiği kazanmaz, bir gün fazlası kazanır.",
    "no-rows": "Satırsız tablo: beş yeni sütun adı, `rows` boş; geçersiz istek alanı satırsızken de INVALID_INPUT.",
    "non-negative-wage": "Ücret `0`, `-0` ve `-0.00` geçerli; hak kazanmayan satırda da `-0.00000001` INVALID_INPUT.",
    "stamp-rate-range": "Damga oranı `0`, `0.99999999` ve `1` geçerli; `1.00000001` ve `-0.00000001` INVALID_INPUT.",
    "half-up-tie": "Esas ücret, brüt ve damga tam yarıda sıfırdan uzağa: 500.5 → 501, 100.005 → 100.01, "
                   "0.005 → 0.01, 0.000000005 → 0.00000001.",
    "exact-base": "Brüt kesin esas ücretten hesaplanır, yazılan yuvarlanmış esas ücretten değil (1000.4 × 10 = "
                  "10004, 1000 × 10 değil).",
    "rounded-chain": "Damga yuvarlanmış brütten, net yuvarlanmış brüt ile damganın kesin farkı.",
    "ineligible-zeros": "Hak kazanmayan satırda `false` ve dört sayısal sütun `decimals` basamaklı 0; yazılmayan "
                        "esas ücret sonuç sınırına girmez.",
    "zero-days": "g = 0 ve `min_days` 0: hak `true`, esas ücret yazılır, brüt, damga ve net 0.",
    "negative-zero": "`-0` ve `-0.00` ücret ile sıfır sonuçlar `0.00` yazılır, `-0.00` değil.",
    "equal-decimal-forms": "`030000.00`, `50000.000`, `040000.0`, `00.00750` sayısal değeriyle hesaplanır; "
                           "hücreler aynen kalır.",
    "exact-names": "Sütun adları harf duyarlı birebir: `gun` ile `Gun`, `id` ile `ID` ayrı; `\" \"` ve `\"  \"` "
                   "yeni sütun adı olarak geçerli.",
    "exact-ids": "Kimlikler birebir: `K1` ile `k1` ayrı, `\" \"` geçerli kimlik; yinelenen `K1` ve boş kimlik "
                 "INVALID_INPUT.",
    "unnamed-columns": "Adı geçmeyen sütunlardaki `1e3`, boş ve `abc` gibi hücreler denetlenmez, aynen kopyalanır.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "duplicate-id"
OGRETI = ("Hak yalnız gün eşiğiyle belirlenir: hizmet günü asgari günden küçük değilse hak vardır. Esas ücret son "
          "brüt ücretle tavanın küçüğüdür. Brüt tazminat kesin esas ücret × gün / yıl tabanının yuvarlanmışıdır; "
          "damga yuvarlanmış brütten hesaplanıp yuvarlanır ve net, görünen brütten görünen damga çıkarılarak "
          "bulunur. Bütün yuvarlamalar `half_up`, bütün aritmetik kesin kesirledir. Tek bir kural dışı hücre ya "
          "da alan bütün girdiyi geçersiz kılar.")
KAYNAK = ("Kavram: hizmet süresine ve ücret düzeyine bağlı işten ayrılma ödentisi (ILO 158 sayılı Sözleşme md. 12; "
          "kamu malı yapısal eşdeğer 5 U.S.C. § 5595, ABD hükümeti metni). Formül sözleşmenin kendi tanımıdır; "
          "hiçbir kanun, genelge, bordro yazılımı ya da yayından tablo, metin veya kod alınmadı. Beklenen sonuçlar "
          "beceri koşusundan önce elle hesaplandı; yalnız aritmetik denetimi için ayrı bir `fractions.Fraction` "
          "hesabıyla karşılaştırıldı (beceri kodu değil). Sözleşmenin üç elle hesaplanmış örneği aynen vektördür; "
          "adımları ayrıca yeniden hesaplandı. Ortak `fabrika/tablo.py` gömülü.")

N = "9" * 32
N_SIFIR = "1" + "0" * 30
UC = "3" + "0" * 29

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her satırda: hak = g ≥ `min_days`; hak varsa E = min(Ü, tavan) (tavan `null` ise E = Ü), esas
= y(E), BT = y(E × g / Y) kesin E'den, DV = y(BT × oran) yuvarlanmış BT'den, NT = BT − DV kesin. y(x) `decimals`
basamağına `half_up`. Hak yoksa `false` ve dört sayısal sütun 0. Yeni sütunlar en sona: hak, esas, brüt, damga,
net. Sütun sırası her vektörde id, gun, ucret (ayrıca yazılmadıkça); yeni sütun adları hak, esas, brut, damga, net.

Varsayımlar ve notlar:
- Sonuç `{"table": {...}}` biçimindedir (sözleşmenin Çıkış bölümü).
- Sonuç sınırı yalnız yazılan değerlere uygulanır ("yazılacak herhangi bir değer"): hak kazanmayan satırda esas
  ücret yazılmadığından (0 yazılır) o satırdaki büyük ücret sınıra girmez.
- `min_days`, `days_per_year` ve `decimals` için JSON `365.0` ya da `2.0` sözleşmeye göre geçersizdir; ama
  vectors.json JCS ile yazıldığından bu değerler `365` ve `2` olur ve girdi geçerli hâle gelir. Bu yüzden bunlar
  için vektör yazılmadı; yalnız burada not edildi.
- `ceiling` ve `stamp_rate` için `-0` yazımı vektörde kullanılmadı: `-0 sıfırdır` notu sözleşmede Hücreler
  bölümündeki desen satırında; istek alanları için ayrıca söylenmiyor.
- `N` = 32 dokuz; `10^30` = 1 ve 30 sıfır; `3·10^29` = 3 ve 29 sıfır.

## contract-example-1
Sözleşme Örnek 1 aynen; adımlar yeniden hesaplandı. Tavan 40000, `min_days` 365, Y 365, oran 0.0075, decimals 2.
K1 3650 ≥ 365; E 30000; BT = 30000 × 3650 / 365 = 30000 × 10 = 300000; DV = 2250; NT = 297750.
K2 E = min(50000, 40000) = 40000; BT = 40 000 000 / 365 = 109589.041095… → 109589.04; DV = 109589.04 × 0.0075 =
821.9178 → 821.92; NT = 109589.04 − 821.92 = 108767.12.
K3 364 < 365 → `false`, `0.00` × 4. K4 365 = 365 → `true`; E 12345.678 → yazılan 12345.68; BT = E × 1 →
12345.68; DV = 12345.68 × 0.0075 = 92.5926 → 92.59; NT = 12253.09. `birim` aynen.

## contract-example-2
Sözleşme Örnek 2 aynen. Tavan `null`, `min_days` 0, Y 360, oran 0.01, decimals 0.
S1 1001 × 180 / 360 = 500.5 → tam yarı → 501; DV 5.01 → 5; NT 496. S2 g 0 → `true`; esas 5000; 0, 0, 0.
S3 2500.4 × 7300 / 360 = 18 252 920 / 360 = 50702.555… → 50703 (2500 × 7300 / 360 = 50694.44… olurdu); esas
2500; DV 507.03 → 507; NT 50196.

## contract-example-3
Sözleşme Örnek 3: Örnek 2 isteği, `rows` [] → sütunlar no, gun, ucret, hak, esas, brut, damga, net; rows [].

## ceiling-360
Tavan 20000.50, `min_days` 180, Y 360, oran 0.00759, decimals 2.
A1 540, 18000 → E 18000; BT = 18000 × 1.5 = 27000; DV = 27000 × 0.00759 = 204.93; NT 26795.07.
A2 1234, 25000 → E 20000.5; 20000.5 × 1234 = 24 680 617; / 360 = 68557 kalan 97 → 68557.2694… → 68557.27;
DV = 68557.27 × 0.00759 = 514.179525 + 6.1701543 = 520.3496793 → 520.35; NT = 68036.92.
A3 179 < 180 → `false`, sıfırlar (ücret 90000 tavanı aşsa da).
A4 180, 20000.50 (tavana eşit) → E 20000.5; BT = 10000.25; DV = 75.9018975 → 75.90; NT = 9924.35.

## no-ceiling-365
Tavan `null`, `min_days` 365, Y 365, oran 0.00759, decimals 2.
B1 730, 45678.90 → BT = 45678.9 × 2 = 91357.80; DV = 685.1835 + 8.222202 = 693.405702 → 693.41; NT 90664.39.
B2 4000, 100000 → BT = 400 000 000 / 365 = 1095890.410958… → 1095890.41; DV = 1095890.41 × 0.00759 =
8219.178075 + 98.6301369 = 8317.8082119 → 8317.81; NT = 1087572.60.
B3 0, 7000 → 0 < 365 → `false`, sıfırlar.

## min-days-threshold
Tavan `null`, `min_days` 365, Y 365, oran 0.0075, decimals 2; ücret her satırda 36500.
364 → `false`. 365 → BT 36500; DV 273.75; NT 36226.25. 366 → BT = 36500 × 366 / 365 = 36600; DV 274.50;
NT 36325.50.

## min-days-max
Tavan `null`, `min_days` 3650, Y 365, oran 0, decimals 0.
P1 3649, `N.5` → `false`, `0` × 4 (ücret yazılmaz; y(N.5) = 10^32 olurdu ama yazılmayan değer sınıra girmez).
P2 3650, 1000 → BT = 1000 × 10 = 10000; DV 0; NT 10000; esas 1000.
P3 36600, 1000 → BT = 36 600 000 / 365 = 100273 kalan 355 → 100273.97… → 100274; DV 0; NT 100274.
P4 0, 1 → `false`, sıfırlar.

## ceiling-equal
Tavan 30000, `min_days` 0, Y 360, oran 0, decimals 8; g her satırda 360 (BT = E).
C1 30000 → E 30000 → `30000.00000000` (esas, brüt, net), damga `0.00000000`.
C2 30000.00000001 → tavana iner → C1 ile aynı. C3 29999.99999999 → E aynen → `29999.99999999`.

## stamp-rate-one
Tavan `null`, `min_days` 0, Y 360, oran 1, decimals 2.
R1 720, 1234.56 → BT 2469.12; DV 2469.12; NT 0.00. R2 1, 36 → BT = 0.1 → 0.10; DV 0.10; NT 0.00.

## stamp-rate-nearly-one
Tavan `null`, `min_days` 0, Y 360, oran 0.99999999, decimals 8; g 360.
R1 100 → BT 100; DV = 99.999999 → `99.99999900`; NT `0.00000100`.
R2 0.5 → BT 0.5; DV = 0.499999995 → 9. basamakta tam yarı → `0.50000000`; NT `0.00000000`.

## integer-digits-max
Tavan `null`, `min_days` 0, Y 360, oran 0.01, decimals 0.
R1 360, N → E N; BT = N; DV = N / 100 = (30 dokuz).99 → 10^30; NT = N − 10^30 = 98 ve 30 dokuz (32 basamak).
R2 36600, 3·10^29 → BT = 3·10^29 × 36600 / 360 = 3·10^29 × 305 / 3 = 305·10^29 (32 basamak); DV = 305·10^27;
NT = 305·10^27 × 99 = 30195·10^27 (32 basamak).
Geçersiz: 10^30 × 36000 / 360 = 10^32 (33 basamak). Ücret `N.5`, decimals 0, hak var → esas y = 10^32.

## fraction-digits-max
Tavan 99999.99999999, `min_days` 0, Y 365, oran 0.25, decimals 8.
F1 73, 1234.56789012 → E aynen; BT = E / 5 = 246.913578024 → 246.91357802; DV = 61.728394505 → tam yarı →
61.72839451; NT = 246.91357802 − 61.72839451 = 185.18518351.
F2 365, 0.00000001 → BT 0.00000001; DV = 0.0000000025 → 0.00000000; NT 0.00000001.
Ücret `1.000000001` (9 kesir basamağı) → INVALID_INPUT.

## half-up-ties
Tavan `null`, `min_days` 0, Y 360, oran 0.005, decimals 2.
H1 360, 100.005 → esas 100.01 (tam yarı); BT 100.01; DV = 0.50005 → 0.50; NT 99.51.
H2 180, 201 → BT 100.5 → 100.50; DV 0.5025 → 0.50; NT 100.00.
H3 360, 1 → BT 1.00; DV = 0.005 → tam yarı → 0.01; NT 0.99.
H4 90, 1 → BT 0.25; DV 0.00125 → 0.00; NT 0.25.
H5 1, 1.8 → BT = 1.8 / 360 = 0.005 → tam yarı → 0.01; DV 0.00005 → 0.00; NT 0.01; esas 1.80.

## exact-base
Tavan 1000.4, `min_days` 0, Y 365, oran 0, decimals 0; g 3650 (× 10).
E1 2000 → E = 1000.4 (tavan) → esas 1000; BT 10004 (yazılan 1000'den 10000 olurdu); NT 10004.
E2 999.6 → E 999.6 → esas 1000; BT 9996; NT 9996.

## rounded-chain
Tavan `null`, `min_days` 0, Y 360, oran 0.5, decimals 2; g 360.
R1 10.005 → esas ve BT 10.01; DV = 10.01 × 0.5 = 5.005 → 5.01 (kesin BT'den 5.0025 → 5.00 olurdu); NT 5.00.
R2 1.014 → esas ve BT 1.01; DV = 0.505 → 0.51; NT = 0.50 (y(1.014 × 0.5) = y(0.507) = 0.51 olurdu).

## ineligible-zeros
Tavan 5000, `min_days` 1000, Y 360, oran 0.0075, decimals 3.
N1 999, 99999 → `false`, `0.000` × 4. N2 0, `-0` → `false`, sıfırlar.
N3 1000, 6000 → E 5000; BT = 5 000 000 / 360 = 13888.888… → 13888.889; DV = 104.16666750 → 104.167;
NT = 13784.722. Ücret `-0.00000001` hak kazanmayan satırda → INVALID_INPUT.

## exact-names
Sütunlar Gun, gun, ID, id, ucret; `id_column` id, `days_column` gun, `wage_column` ucret. Yeni sütunlar `" "`,
`Esas`, `brut`, `Brut`, `"  "`. Tavan `null`, `min_days` 365, Y 360, oran 0.01, decimals 1. `Gun` ve `ID`
denetlenmez (`1e3`, boş, `-`, `y`).
K1 720, 1000 → BT 2000.0; DV 20.0; NT 1980.0. `" "` (boşluk kimlik) 720, 1000 → aynı. k1 360 < 365 → `false`.

## equal-decimal-forms
Tavan `040000.0` = 40000, `min_days` 365, Y 365, oran `00.00750` = 0.0075, decimals 2.
Q1 730, `030000.00` → E 30000; BT 60000; DV 450; NT 59550. Q2 365, `50000.000` → E 40000; BT 40000; DV 300;
NT 39700. Hücreler aynen kalır.

## negative-zero
Tavan 0, `min_days` 0, Y 360, oran 0, decimals 2. Her satır `true`; E = min(Ü, 0) = 0 → `0.00` × 4.
Z1 720, 5000. Z2 0, `-0`. Z3 360, `-0.00`. Z4 1, 0. `-0.00` yazılmaz.
Tavan `-0.00000001` → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, ekler: [s + e for s, e in zip(satirlar, ekler)]  # noqa: E731
YENI = ["hak", "esas", "brut", "damga", "net"]
IGU = ["id", "gun", "ucret"]
IGU_OUT = IGU + YENI


def B(tablo, tavan, asgari, taban, oran, ondalik, kimlik="id", gun="gun", ucret="ucret", hak="hak", esas="esas",
      brut="brut", damga="damga", net="net"):
    return {"table": tablo, "id_column": kimlik, "days_column": gun, "wage_column": ucret, "ceiling": tavan,
            "min_days": asgari, "days_per_year": taban, "stamp_rate": oran, "eligible_column": hak,
            "capped_wage_column": esas, "gross_column": brut, "stamp_column": damga, "net_column": net,
            "decimals": ondalik}


def YOK(ondalik):
    sifir = "0" if ondalik == 0 else "0." + "0" * ondalik
    return ["false", sifir, sifir, sifir, sifir]


def VAR(*degerler):
    return ["true", *degerler]


ORNEK1_SUTUN = ["personel", "gun", "son_brut", "birim"]
ORNEK1 = [["K1", "3650", "30000", "uretim"], ["K2", "1000", "50000", "satis"], ["K3", "364", "25000", "depo"],
          ["K4", "365", "12345.678", "idari"]]
ORNEK2_SUTUN = ["no", "gun", "ucret"]
ORNEK2 = [["S1", "180", "1001"], ["S2", "0", "5000"], ["S3", "7300", "2500.4"]]


def ORNEK1_B(tablo):
    return B(tablo, "40000", 365, 365, "0.0075", 2, kimlik="personel", ucret="son_brut", esas="esas_ucret",
             brut="brut_tazminat", net="net_tazminat")


def ORNEK2_B(tablo):
    return B(tablo, None, 0, 360, "0.01", 0, kimlik="no")


TAVAN360 = [["A1", "540", "18000"], ["A2", "1234", "25000"], ["A3", "179", "90000"], ["A4", "180", "20000.50"]]
TAVANSIZ365 = [["B1", "730", "45678.90"], ["B2", "4000", "100000"], ["B3", "0", "7000"]]
ESIK = [["E364", "364", "36500"], ["E365", "365", "36500"], ["E366", "366", "36500"]]
ESIK_UST = [["P1", "3649", N + ".5"], ["P2", "3650", "1000"], ["P3", "36600", "1000"], ["P4", "0", "1"]]
TAVAN_ESIT = [["C1", "360", "30000"], ["C2", "360", "30000.00000001"], ["C3", "360", "29999.99999999"]]
ORAN_BIR = [["R1", "720", "1234.56"], ["R2", "1", "36"]]
ORAN_YAKIN = [["R1", "360", "100"], ["R2", "360", "0.5"]]
BUYUK = [["R1", "360", N], ["R2", "36600", UC]]
KESIR = [["F1", "73", "1234.56789012"], ["F2", "365", "0.00000001"]]
YARI = [["H1", "360", "100.005"], ["H2", "180", "201"], ["H3", "360", "1"], ["H4", "90", "1"], ["H5", "1", "1.8"]]
KESIN = [["E1", "3650", "2000"], ["E2", "3650", "999.6"]]
ZINCIR = [["R1", "360", "10.005"], ["R2", "360", "1.014"]]
HAKSIZ = [["N1", "999", "99999"], ["N2", "0", "-0"], ["N3", "1000", "6000"]]
ADLAR_SUTUN = ["Gun", "gun", "ID", "id", "ucret"]
ADLAR = [["1e3", "720", "", "K1", "1000"], ["", "720", "-", " ", "1000"], ["abc", "360", "y", "k1", "1000"]]
BICIM = [["Q1", "730", "030000.00"], ["Q2", "365", "50000.000"]]
EKSI_SIFIR = [["Z1", "720", "5000"], ["Z2", "0", "-0"], ["Z3", "360", "-0.00"], ["Z4", "1", "0"]]

TEK = lambda gun="400", ucret="30000": T(IGU, [["K1", gun, ucret]])  # noqa: E731
GB = lambda tablo=None, **k: B(tablo or TEK(), k.pop("tavan", "40000"), k.pop("asgari", 365),  # noqa: E731
                               k.pop("taban", 365), k.pop("oran", "0.0075"), k.pop("ondalik", 2), **k)
SIFIRLI = {"tavan": None, "asgari": 0, "taban": 360, "oran": "0", "ondalik": 0}

VEKTORLER = [
    {"id": "contract-example-1", "case": "typical",
     "covers": ["base-365", "ceiling-set", "ineligible-zeros", "min-days-threshold", "unnamed-columns"],
     "oracle": "contract-example-1", "input": ORNEK1_B(T(ORNEK1_SUTUN, ORNEK1)),
     "expected": SONUC(ORNEK1_SUTUN + ["hak", "esas_ucret", "brut_tazminat", "damga", "net_tazminat"],
                       EK(ORNEK1, [VAR("30000.00", "300000.00", "2250.00", "297750.00"),
                                   VAR("40000.00", "109589.04", "821.92", "108767.12"), YOK(2),
                                   VAR("12345.68", "12345.68", "92.59", "12253.09")]))},
    {"id": "contract-example-2", "case": "typical",
     "covers": ["base-360", "ceiling-null", "decimals-range", "exact-base", "half-up-tie", "zero-days"],
     "oracle": "contract-example-2", "input": ORNEK2_B(T(ORNEK2_SUTUN, ORNEK2)),
     "expected": SONUC(ORNEK2_SUTUN + YENI, EK(ORNEK2, [VAR("1001", "501", "5", "496"), VAR("5000", "0", "0", "0"),
                                                         VAR("2500", "50703", "507", "50196")]))},
    {"id": "ceiling-360", "case": "typical", "covers": ["base-360", "ceiling-equal", "ceiling-set"],
     "oracle": "ceiling-360", "input": B(T(IGU, TAVAN360), "20000.50", 180, 360, "0.00759", 2),
     "expected": SONUC(IGU_OUT, EK(TAVAN360, [VAR("18000.00", "27000.00", "204.93", "26795.07"),
                                              VAR("20000.50", "68557.27", "520.35", "68036.92"), YOK(2),
                                              VAR("20000.50", "10000.25", "75.90", "9924.35")]))},
    {"id": "no-ceiling-365", "case": "typical", "covers": ["base-365", "ceiling-null"], "oracle": "no-ceiling-365",
     "input": B(T(IGU, TAVANSIZ365), None, 365, 365, "0.00759", 2),
     "expected": SONUC(IGU_OUT, EK(TAVANSIZ365, [VAR("45678.90", "91357.80", "693.41", "90664.39"),
                                                 VAR("100000.00", "1095890.41", "8317.81", "1087572.60"), YOK(2)]))},
    # sınırlar
    {"id": "contract-example-3", "case": "boundary", "covers": ["no-rows"], "oracle": "contract-example-3",
     "input": ORNEK2_B(T(ORNEK2_SUTUN, [])), "expected": SONUC(ORNEK2_SUTUN + YENI, [])},
    {"id": "min-days-threshold", "case": "boundary", "covers": ["min-days-threshold"], "oracle": "min-days-threshold",
     "input": B(T(IGU, ESIK), None, 365, 365, "0.0075", 2),
     "expected": SONUC(IGU_OUT, EK(ESIK, [YOK(2), VAR("36500.00", "36500.00", "273.75", "36226.25"),
                                          VAR("36500.00", "36600.00", "274.50", "36325.50")]))},
    {"id": "min-days-max", "case": "boundary",
     "covers": ["days-range", "decimals-range", "ineligible-zeros", "min-days-range", "stamp-rate-range"],
     "oracle": "min-days-max", "input": B(T(IGU, ESIK_UST), None, 3650, 365, "0", 0),
     "expected": SONUC(IGU_OUT, EK(ESIK_UST, [YOK(0), VAR("1000", "10000", "0", "10000"),
                                              VAR("1000", "100274", "0", "100274"), YOK(0)]))},
    {"id": "ceiling-equal", "case": "boundary",
     "covers": ["ceiling-equal", "decimals-range", "fraction-digits-max", "stamp-rate-range"],
     "oracle": "ceiling-equal", "input": B(T(IGU, TAVAN_ESIT), "30000", 0, 360, "0", 8),
     "expected": SONUC(IGU_OUT, EK(TAVAN_ESIT, [
         VAR("30000.00000000", "30000.00000000", "0.00000000", "30000.00000000"),
         VAR("30000.00000000", "30000.00000000", "0.00000000", "30000.00000000"),
         VAR("29999.99999999", "29999.99999999", "0.00000000", "29999.99999999")]))},
    {"id": "stamp-rate-one", "case": "boundary", "covers": ["stamp-rate-range"], "oracle": "stamp-rate-one",
     "input": B(T(IGU, ORAN_BIR), None, 0, 360, "1", 2),
     "expected": SONUC(IGU_OUT, EK(ORAN_BIR, [VAR("1234.56", "2469.12", "2469.12", "0.00"),
                                              VAR("36.00", "0.10", "0.10", "0.00")]))},
    {"id": "stamp-rate-nearly-one", "case": "boundary", "covers": ["decimals-range", "half-up-tie", "stamp-rate-range"],
     "oracle": "stamp-rate-nearly-one", "input": B(T(IGU, ORAN_YAKIN), None, 0, 360, "0.99999999", 8),
     "expected": SONUC(IGU_OUT, EK(ORAN_YAKIN, [
         VAR("100.00000000", "100.00000000", "99.99999900", "0.00000100"),
         VAR("0.50000000", "0.50000000", "0.50000000", "0.00000000")]))},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": B(T(IGU, BUYUK), None, 0, 360, "0.01", 0),
     "expected": SONUC(IGU_OUT, EK(BUYUK, [VAR(N, N, N_SIFIR, "98" + "9" * 30),
                                           VAR(UC, "305" + "0" * 29, "305" + "0" * 27, "30195" + "0" * 27)]))},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max", "half-up-tie"],
     "oracle": "fraction-digits-max", "input": B(T(IGU, KESIR), "99999.99999999", 0, 365, "0.25", 8),
     "expected": SONUC(IGU_OUT, EK(KESIR, [VAR("1234.56789012", "246.91357802", "61.72839451", "185.18518351"),
                                           VAR("0.00000001", "0.00000001", "0.00000000", "0.00000001")]))},
    # uçlar
    {"id": "half-up-ties", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-ties",
     "input": B(T(IGU, YARI), None, 0, 360, "0.005", 2),
     "expected": SONUC(IGU_OUT, EK(YARI, [VAR("100.01", "100.01", "0.50", "99.51"),
                                          VAR("201.00", "100.50", "0.50", "100.00"),
                                          VAR("1.00", "1.00", "0.01", "0.99"), VAR("1.00", "0.25", "0.00", "0.25"),
                                          VAR("1.80", "0.01", "0.00", "0.01")]))},
    {"id": "exact-base", "case": "edge", "covers": ["ceiling-set", "exact-base"], "oracle": "exact-base",
     "input": B(T(IGU, KESIN), "1000.4", 0, 365, "0", 0),
     "expected": SONUC(IGU_OUT, EK(KESIN, [VAR("1000", "10004", "0", "10004"), VAR("1000", "9996", "0", "9996")]))},
    {"id": "rounded-chain", "case": "edge", "covers": ["half-up-tie", "rounded-chain"], "oracle": "rounded-chain",
     "input": B(T(IGU, ZINCIR), None, 0, 360, "0.5", 2),
     "expected": SONUC(IGU_OUT, EK(ZINCIR, [VAR("10.01", "10.01", "5.01", "5.00"),
                                            VAR("1.01", "1.01", "0.51", "0.50")]))},
    {"id": "ineligible-zeros", "case": "edge", "covers": ["ineligible-zeros", "negative-zero"],
     "oracle": "ineligible-zeros", "input": B(T(IGU, HAKSIZ), "5000", 1000, 360, "0.0075", 3),
     "expected": SONUC(IGU_OUT, EK(HAKSIZ, [YOK(3), YOK(3),
                                            VAR("5000.000", "13888.889", "104.167", "13784.722")]))},
    {"id": "exact-names", "case": "edge", "covers": ["exact-ids", "exact-names", "unnamed-columns"],
     "oracle": "exact-names",
     "input": B(T(ADLAR_SUTUN, ADLAR), None, 365, 360, "0.01", 1, hak=" ", esas="Esas", brut="brut", damga="Brut",
                net="  "),
     "expected": SONUC(ADLAR_SUTUN + [" ", "Esas", "brut", "Brut", "  "],
                       EK(ADLAR, [VAR("1000.0", "2000.0", "20.0", "1980.0"),
                                  VAR("1000.0", "2000.0", "20.0", "1980.0"), YOK(1)]))},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["ceiling-set", "equal-decimal-forms"],
     "oracle": "equal-decimal-forms", "input": B(T(IGU, BICIM), "040000.0", 365, 365, "00.00750", 2),
     "expected": SONUC(IGU_OUT, EK(BICIM, [VAR("30000.00", "60000.00", "450.00", "59550.00"),
                                           VAR("40000.00", "40000.00", "300.00", "39700.00")]))},
    {"id": "negative-zero", "case": "edge", "covers": ["ceiling-zero", "negative-zero", "non-negative-wage", "zero-days"],
     "oracle": "negative-zero", "input": B(T(IGU, EKSI_SIFIR), "0", 0, 360, "0", 2),
     "expected": SONUC(IGU_OUT, EK(EKSI_SIFIR, [VAR("0.00", "0.00", "0.00", "0.00")] * 4))},
    # geçersizler: sınırların hemen dışı
    {"id": "days-over", "case": "invalid", "covers": ["days-range"], "oracle": "sozlesme",
     "input": GB(TEK("36601"), **SIFIRLI)},
    {"id": "days-negative-zero", "case": "invalid", "covers": ["days-range"], "oracle": "sozlesme",
     "input": GB(TEK("-0"), **SIFIRLI)},
    {"id": "min-days-over", "case": "invalid", "covers": ["min-days-range"], "oracle": "sozlesme",
     "input": GB(asgari=3651)},
    {"id": "min-days-negative", "case": "invalid", "covers": ["min-days-range"], "oracle": "sozlesme",
     "input": GB(asgari=-1)},
    {"id": "stamp-rate-over", "case": "invalid", "covers": ["stamp-rate-range"], "oracle": "sozlesme",
     "input": GB(oran="1.00000001")},
    {"id": "stamp-rate-negative", "case": "invalid", "covers": ["stamp-rate-range"], "oracle": "sozlesme",
     "input": GB(oran="-0.00000001")},
    {"id": "ceiling-negative", "case": "invalid", "covers": ["ceiling-zero"], "oracle": "sozlesme",
     "input": GB(tavan="-0.00000001")},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": GB(ondalik=9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": GB(ondalik=-1)},
    {"id": "integer-digits-over-product", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": GB(TEK("36000", N_SIFIR), **SIFIRLI)},
    {"id": "integer-digits-over-rounding", "case": "invalid", "covers": ["half-up-tie", "integer-digits-max"],
     "oracle": "sozlesme", "input": GB(TEK("360", N + ".5"), **SIFIRLI)},
    {"id": "fraction-digits-over-wage", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": GB(TEK("400", "1.000000001"))},
    {"id": "no-rows-invalid-rate", "case": "invalid", "covers": ["no-rows", "stamp-rate-range"], "oracle": "sozlesme",
     "input": GB(T(IGU, []), oran="1.01")},
    {"id": "wage-negative-ineligible", "case": "invalid", "covers": ["ineligible-zeros", "non-negative-wage"],
     "oracle": "sozlesme", "input": GB(TEK("100", "-0.00000001"))},
    # geçersizler: kimlik, adlar, şema
    {"id": "duplicate-id", "case": "invalid", "covers": ["exact-ids"], "oracle": "sozlesme",
     "input": GB(T(IGU, [["K1", "400", "30000"], ["K1", "500", "20000"]]))},
    {"id": "id-empty", "case": "invalid", "covers": ["exact-ids"], "oracle": "sozlesme",
     "input": GB(T(IGU, [["K1", "400", "30000"], ["", "500", "20000"]]))},
    {"id": "ceiling-missing", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in GB().items() if k != "ceiling"}},
    {"id": "days-per-year-366", "case": "invalid", "oracle": "sozlesme", "input": GB(taban=366)},
    {"id": "net-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": GB(T(["id", "gun", "ucret", "net"], [["K1", "400", "30000", "x"]]))},
    {"id": "new-columns-same", "case": "invalid", "oracle": "sozlesme", "input": GB(brut="net")},
    {"id": "input-columns-same", "case": "invalid", "oracle": "sozlesme",
     "input": GB(T(["id", "gun"], [["K1", "400"]]), ucret="gun")},
]
