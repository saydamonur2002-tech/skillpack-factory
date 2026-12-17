from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "safety-stock-service-level"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute per-row safety stock SS = z * sigma * sqrt(L) from demand standard deviation, lead time and "
            "service-level z columns with a fixed 50-digit decimal path, and append it as a new column.")
GOVDE = (
    "Her satırda dönem başına talep standart sapması σ (`std_column`), σ'nın dönemi cinsinden tedarik süresi L "
    "(`lead_time_column`) ve servis düzeyi z değerinden (`z_column`) emniyet stokunu SS = z · σ · √L ile hesaplar ve "
    "`output_column` adıyla tablonun en sonuna ekler. Dönem talepleri bağımsız ve aynı σ'lıysa L dönemlik talebin "
    "standart sapması σ·√L'dir; SS bunun z katıdır. z doğrudan verilir; servis yüzdesinden z hesaplanmaz. Birim "
    "dönüşümü yapılmaz. Kapsam dışı: σ_L terimi, talep ortalaması ve yeniden sipariş noktası, dolum oranı, R + L, "
    "σ kestirimi, tam sayıya ya da paket katına yuvarlama, EOQ.\n\n"
    "Girdi: `table`, `std_column`, `lead_time_column`, `z_column`, `output_column`, `decimals` (0–8 JSON tam "
    "sayısı); altısı zorunlu, başka alan yok. Üç değer sütunu tabloda vardır ve birbirinden farklıdır; "
    "`output_column` tabloda yoktur. Adlar birebir dizgi eşitliğiyle eşleşir (harf duyarlı, kırpma yok; `\" \"` "
    "geçerli ad, `\"\"` geçersiz). Ad ve `decimals` kuralları satır olmasa da doğrulanır.\n\n"
    "Değerler: üç sütunda hücre ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç, baştaki sıfırlar "
    "geçerli) ve ≥ 0; `-0` sıfırdır. σ, L ya da z sıfırsa SS = 0. Eksi değer, boş, boşluklu, `+`, üs, virgül, `%` "
    "ya da birimli hücre geçersizdir. z için üst sınır yoktur (`95` yüzde değil z = 95 sayılır). Adı geçmeyen "
    "sütunlar denetlenmez ve aynen taşınır.\n\n"
    "Hesap yolu (bağlayıcı; kayan nokta yok): K = 50 anlamlı basamak, ROUND_HALF_EVEN. r = K.sqrt(L); a = z × σ "
    "kesin; SS50 = K.multiply(a, r); sonra SS50 tek kez `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan "
    "uzağa) yuvarlanır. `half_up` kesin değere değil 50 basamaklı SS50'ye uygulanır. Sonuç tam `decimals` kesir "
    "basamağıyla yazılır (`decimals` 0 ise nokta yok); `-0`, üs gösterimi ve birim yazılmaz.\n\n"
    "Önkoşullar: yuvarlanmış SS'nin tam kısmı 32 basamağı aşarsa (≥ 10^32, yuvarlamayla ulaşma dahil) girdi "
    "geçersizdir. Her satır başlık genişliğindedir; satırlar bağımsızdır, yinelenen satırlar ayrı hesaplanır. "
    "Girdi sütunları ve hücreleri değişmeden kalır. Kurala uymayan tek bir hücre ya da alan bütün girdiyi "
    "INVALID_INPUT yapar. Satırsız tablo: yalnız `output_column` adı eklenir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "std_column", "lead_time_column", "z_column", "output_column", "decimals"],
    "description": "Tablo, σ, tedarik süresi ve z sütunlarının adları, yeni sütun adı ve kesir basamağı.",
    "properties": {
        "table": TABLO, "std_column": SUTUN_ADI, "lead_time_column": SUTUN_ADI, "z_column": SUTUN_ADI,
        "output_column": SUTUN_ADI, "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["contract-example", "exact-sqrt", "irrational-sqrt"]
SINIRLAR = ["cell-integer-digits", "decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows",
            "zero-inputs"]
UCLAR = ["column-name-forms", "duplicate-rows", "equal-decimal-forms", "fifty-digit-rounding", "half-up-tie",
         "negative-zero", "percent-like-z", "unnamed-columns-ignored"]
KAPSAM = {
    "contract-example": "Sözleşme örneği 1: tam kare L, irrasyonel √L, L = 0, z = 0, kesirli L, adı geçmeyen "
                        "sütunda boş hücre.",
    "exact-sqrt": "L tam kare (1, 16, 0.25, 2.25, 0.01, 100): r kesin, SS kesin.",
    "irrational-sqrt": "L tam kare değil (2, 5, 10, 0.5, 3, 12.5): r ve SS50 50 basamaklı, sonra `half_up`.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 (satırsız tabloda), -1 ve `\"2\"` INVALID_INPUT.",
    "zero-inputs": "σ, L ya da z = 0 ve en küçük artı değer `0.00000001` geçerli; hemen dışı `-0.00000001` her üç "
                   "sütunda INVALID_INPUT.",
    "integer-digits-max": "Yuvarlanmış SS 32 tam basamak geçerli; çarpımla 10^32 ya da yuvarlamayla 10^32'ye "
                          "ulaşma INVALID_INPUT.",
    "cell-integer-digits": "Hücrede 32 tam basamak (baştaki sıfırlarla) geçerli; 33 tam basamak INVALID_INPUT.",
    "fraction-digits-max": "Hücrede 8 kesir basamağı geçerli; 9 kesir basamağı INVALID_INPUT.",
    "no-rows": "Sözleşme örneği 3: satırsız tablo, yalnız sütun adı eklenir; çıkış adı tabloda varsa ya da adı "
               "geçen sütun yoksa satırsızken de INVALID_INPUT.",
    "half-up-tie": "SS50 tam yarıda sıfırdan uzağa: `0.125` → `0.13`, `0.005` → `0.01`, `0.025` → `0.03`, "
                   "sözleşme örneği 2'de `2.5` → `3`, `22.5` → `23`; yarının hemen altı aşağı.",
    "fifty-digit-rounding": "Kesin SS yarının hemen altında, 50 basamağa yuvarlanınca tam yarı olur ve `half_up` "
                            "yukarı yuvarlar; bir basamak daha küçük kuyrukta aşağı kalır.",
    "negative-zero": "σ, L ya da z `-0`: sonuç `0.00` (`-0.00` değil), girdi hücresi `-0` aynen kalır.",
    "equal-decimal-forms": "`020`, `04`, `1.650`, `20.00000000`, `4.0`, `0035.5` gibi yazımlar sayısal "
                           "değerleriyle hesaplanır; hücreler olduğu gibi kalır.",
    "column-name-forms": "Harf duyarlı adlar (`SS` varken çıkış `ss`; `Z` ile `z` ayrı), boşluklu adlar, adı geçen "
                         "sütunlar tabloda farklı sırada.",
    "duplicate-rows": "Birebir aynı satırlar ayrı ve aynı biçimde hesaplanır; tekilleştirme yok.",
    "unnamed-columns-ignored": "Adı geçmeyen sütundaki `abc`, `1e3`, `\"\"`, ` 5` gibi hücreler denetlenmez, "
                               "aynen taşınır.",
    "percent-like-z": "Yüzde gibi yazılmış z (`95`, `99.9`, `97.5`) denetlenmez ve z olarak hesaplanır.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "z-negative-tiny"
OGRETI = ("Emniyet stoku SS = z · σ · √L, sabit bir yolla hesaplanır: √L 50 anlamlı basamakta, z·σ kesin, çarpım "
          "50 basamağa yarımda çifte, en sonda bir kez `decimals` basamağa `half_up`. σ, L ve z sıfır ya da artıdır; "
          "tek bir eksi ya da biçimsiz hücre bütün girdiyi geçersiz kılar. Sonuç tam `decimals` kesir basamağıyla "
          "yazılır, `-0` yazılmaz.")
KAYNAK = ("Formül: bağımsız ve aynı dağılımlı dönem taleplerinde varyansların toplanması (L·σ²) ve standart normal "
          "z katı; standart normal tanımı için NIST/SEMATECH e-Handbook of Statistical Methods §1.3.6.6.1 (ABD "
          "hükümeti, kamu malı). Beklenen değerler beceri koşusundan önce sözleşmedeki adımlarla elle hesaplandı; "
          "yalnız aritmetik denetimi için Python `decimal` (sözleşmedeki K bağlamı) ve `fractions.Fraction` ile kesin "
          "çarpım ve karekök basamakları karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

N = "9" * 32
U31 = "1" + "0" * 31
H31 = "5" + "0" * 31
M1 = "10000000000000000000039943373417"
M2 = "10000000000000000000071306616006"
S1 = "81000059071650179720202122511937.47359550"
S2 = "81000059071650179720456164962176.22306741"
ZE = "1234.56700089"

BEKLENEN_MD = f"""# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı, sözleşmedeki sırayla: (1) hücreler kesin ondalık; (2) r = √L, 50 anlamlı basamağa yarımda çifte
(L tam kareyse kesin); (3) a = z·σ kesin; (4) SS50 = a·r, 50 anlamlı basamağa yarımda çifte; (5) SS50 `decimals`
kesir basamağına `half_up` (tam yarıda sıfırdan uzağa). Karekök basamakları uzun karekökle bulundu, yalnız aritmetik
denetimi için Python `decimal` (prec 50) ve `fractions.Fraction` ile karşılaştırıldı (beceri kodu değil).
Aşağıda r ve SS50 50 basamaklı ara değerlerdir.

Varsayımlar ve notlar:
- Sonuç `{{"table": {{...}}}}` biçimindedir; yeni sütun en sona eklenir, girdi hücreleri değişmez.
- `decimals` için JSON `2.0` geçersizdir (sözleşme), ama vectors.json JCS ile yazıldığından `2.0` değeri `2` olur ve
  girdi geçerli hâle gelir; bu yüzden `2.0` vektörü yazılmadı. `"2"` (metin) vektörü var.
- Sözleşmede açıkça yazmayan noktalar vektörle sınanmadı: `-0.0` ve `-0.00000000` yazımları (yalnız `-0` sınandı);
  K'de `InvalidOperation`/`Overflow` (sözleşmeye göre geçerli aralıkta oluşmaz).

## contract-example
Sözleşme örneği 1, `decimals` 2.
A: r = 2; a = 1.65·20 = 33; SS50 = 66 → 66.00.
B: r = √7 = 2.6457513110645905905016157536392604257102591830825; a = 1.28·35.5 = 45.44;
SS50 = 120.22293957477499643239341984536799374427417727927 → 120.22.
C: L = 0 → r = 0 → 0.00. D: z = 0 → a = 0 → 0.00.
E: r = √2.5 = 1.5811388300841896659994467722163592668597775696626; a = 1.96·8.4 = 16.464;
SS50 = 26.031869698506098661014891657770138969579377906925 → 26.03. `not` sütunundaki `""` ve `x` aynen.

## exact-sqrt
`decimals` 2. (σ, L, z): (10, 1, 1.645): r 1, SS 16.45 → 16.45. (12.5, 16, 2): r 4, a 25, SS 100 → 100.00.
(3.2, 0.25, 1.28): r 0.5, a 4.096, SS 2.048 → 3. basamak 8 → 2.05. (40, 2.25, 2.326): r 1.5, a 93.04,
SS 139.56 → 139.56. (7, 0.01, 3): r 0.1, a 21, SS 2.1 → 2.10. (15, 100, 1.04): r 10, a 15.6, SS 156 → 156.00.

## irrational-sqrt
`decimals` 3.
(20, 2, 1.645): r = √2 = 1.4142135623730950488016887242096980785696718753769; a = 32.9;
SS50 = 46.527626202074827105575559026499066784942204699900 → 4. basamak 6 → 46.528.
(100, 5, 2.054): r = √5 = 2.2360679774997896964091736687312762354406183596115; a = 205.4;
SS50 = 459.28836257845680364244427155740413875950301106420 → 459.288.
(0.75, 10, 1.282): r = √10 = 3.1622776601683793319988935444327185337195551393252; a = 0.9615;
SS50 = 3.0405299702518967277169361429720588701713522664612 → 3.041.
(18, 0.5, 1.751): r = √0.5 = 0.70710678118654752440084436210484903928483593768847; a = 31.518;
SS50 = 22.286591529437604874065812604820632020179459084065 → 22.287.
(250, 3, 2.576): r = √3 = 1.7320508075688772935274463415058723669428052538104; a = 644;
SS50 = 1115.4407200743569770316754439297818043111665834539 → 1115.441.
(6, 12.5, 0.674): r = √12.5 = 3.5355339059327376220042218105242451964241796884424; a = 4.044;
SS50 = 14.297699115591990943385073001760047574339382660061 → 14.298.

## decimals-range
`decimals` 0: sözleşme örneği 2 (bkz. half-up-tie): 3, 23, 36, 0; çıkış adı `" "`.
Satır 3: r = √3 (yukarıda); a = 20.5; SS50 = 35.507041555161984517312650000870383522327507703113 → 36.
`decimals` 8: (1, 2, 1): SS50 = √2 → 1.41421356 (9. basamak 2). (3, 7, 1): SS50 = 3·√7 =
7.9372539331937717715048472609177812771307775492475 → 7.93725393 (9. basamak 3). (2.5, 0.5, 1.96): a = 4.9;
SS50 = 3.4648232278140828695641373743137602924956960946735 → 3.46482323 (9. basamak 7). (12, 30, 2.33):
r = √30 = 5.4772255750516611345696978280080213395274469499798; a = 27.96;
SS50 = 153.14322707844444532256875127110427665318741672144 → 153.14322708.
`decimals` 9 (satırsız tabloda), -1 ve `"2"` → INVALID_INPUT.

## zero-inputs
`decimals` 8. (0, 4, 1.65) → 0.00000000; (20, 0, 1.65) → r 0 → 0.00000000; (20, 4, 0) → 0.00000000.
En küçük artı değerler: (0.00000001, 1, 1) → 0.00000001; (1, 0.00000001, 1) → r = 0.0001 → 0.00010000;
(1, 1, 0.00000001) → 0.00000001. Hemen dışı: σ, L ya da z `-0.00000001` (Örnek 1'de tek hücre) → INVALID_INPUT.

## integer-digits-max
`decimals` 0. N = 32 dokuz.
(N, 1, 1) → N. (N.4, 1, 1): SS50 = N.4 → N. (5·10^31, 2, 1): a = 5·10^31;
SS50 = 70710678118654752440084436210484.903928483593768845 (50 basamak) → 70710678118654752440084436210485 (32
basamak). (1, 1, N) → N (z üst sınırsız). (N, 0.25, 2): r 0.5, a = 2N, SS50 = N → N.
Hemen dışı: (10^31, 1, 10) → SS = 10^32 (33 basamak) → INVALID_INPUT. (N.5, 1, 1): SS50 = N.5, `half_up` →
10^32 → INVALID_INPUT.

## cell-integer-digits
σ `{"0" * 30}20` (32 basamak = 20), L `{"0" * 31}4` (= 4), z `{"0" * 31}1.65` (32 tam basamak = 1.65), `decimals` 2:
r 2, a 33, SS 66 → 66.00; hücreler aynen. 33 basamaklı σ `{"0" * 31}20` → INVALID_INPUT.

## fraction-digits-max
`decimals` 8. (1.12345678, 1.00000000, 2.00000001): r = 1 (kesin, `1.0000`); a = 1.12345678·2 +
1.12345678·0.00000001 = 2.24691356 + 0.0000000112345678 = 2.2469135712345678 = SS50; 8. basamaktan sonra kalan
0.0000000012345678 < 0.000000005 → 2.24691357. (0.00000003, 0.00000004, 0.50000000): r = 0.0002; a = 0.000000015; SS = 3·10^-12 →
0.00000000. L `1.000000001` (9 kesir basamağı) → INVALID_INPUT.

## no-rows
Sözleşme örneği 3: columns [s, L, z], rows [] → columns [s, L, z, " "], rows []. Satırsızken çıkış adı `z`
(tabloda var) ya da `lead_time_column` `T` (tabloda yok) → INVALID_INPUT.

## half-up-tie
Sözleşme örneği 2, `decimals` 0: (5, 0.25, 1): r 0.5, a 5, SS50 2.5 tam yarı → 3 (yarımda çift 2 verirdi).
(5, 9, 1.5): r 3, a 7.5, SS50 22.5 → 23. (10, 3, 2.05): 35.507… → 36. (-0, 16, 2) → 0.
`decimals` 2: (0.125, 1, 1) → 0.125 tam yarı → 0.13. (0.0625, 4, 1): r 2 → 0.125 → 0.13. (2.5, 0.01, 0.5):
r 0.1, a 1.25 → 0.125 → 0.13. (0.005, 1, 1) → 0.01 (yarımda çift 0.00 verirdi). (0.025, 1, 1) → 0.03 (yarımda çift
0.02). Yarının hemen altı: (0.12499999, 1, 1) → 0.12.

## fifty-digit-rounding
`decimals` 0, L = 0.00000001 → r = 0.0001 (kesin), z = {ZE}.
Satır 1: σ = {S1}; a = z·σ = 100000000000000000000399433734174999.9999999999999950 (kesin, 52 basamak);
kesin SS = a·0.0001 = {M1}.49999999999999999950 (52 anlamlı basamak). 50 basamağa yarımda çifte: 18. kesir
basamağı 9, kalan 50 tam yarı, 9 tek → yukarı → SS50 = {M1}.500000000000000000. `half_up` → {M1[:-1]}8.
(Kesin değere `half_up` uygulansaydı {M1} çıkardı; sözleşmeye aykırı.)
Satır 2: σ = {S2}; a = 100000000000000000000713066160064999.9999999999999949;
kesin SS = {M2}.49999999999999999949 → 50 basamakta kalan 49 < 50 → SS50 = {M2}.499999999999999999 → {M2}.
σ değerleri z ile tam bölünecek biçimde seçildi (a = SS·10^4, z | a); çarpım Fraction ile denetlendi.

## negative-zero
`decimals` 2: (-0, 4, 1.65), (20, -0, 1.65), (20, 4, -0) → 0.00 (her biri sıfır sonuç; `-0.00` yazılmaz).
Girdi hücreleri `-0` aynen kalır.

## equal-decimal-forms
`decimals` 2: (`020`, `04`, `1.650`) = (20, 4, 1.65) → 66.00. (`20.00000000`, `4.0`, `01.65`) → r = 2 → 66.00.
(`0035.5`, `7.00`, `1.28`) = (35.5, 7, 1.28) → sözleşme örneği 1 B satırı → 120.22.

## column-name-forms
Sütunlar `z`, `SS`, `σ gün`, `" L "`, `Z`; std `σ gün`, L `" L "`, z `z`, çıkış `ss` (`SS` var, harf duyarlı).
`decimals` 2. (σ 20, L 4, z 1.65) → 66.00. (σ 10, L 9, z 2) → r 3, a 20 → 60.00. `Z` sütunundaki `x`, `-5` ve `SS`
sütunundaki `eski` denetlenmez.

## duplicate-rows
`decimals` 1. (10, 2, 1.645) üç kez (biri farklı açıklamayla) ve bir kez farklı ürünle: a = 16.45;
SS50 = 23.263813101037413552787779513249533392471102349950 → 23.3, her satırda ayrı. (7.5, 3, 2.33): a = 17.475;
SS50 = 30.267587862266130704392124817815119612325521810337 → 30.3.

## unnamed-columns-ignored
duplicate-rows vektöründe `aciklama` sütunu `abc`, `1e3`, `""`, `" 5"` içerir; denetlenmez, aynen taşınır.

## percent-like-z
`decimals` 0. (2, 4, 95): r 2, a 190 → 380. (1, 1, 99.9) → 99.9 → 100. (3, 2, 97.5): a = 292.5;
SS50 = 413.65746699413030177449395183133668798162902354774 → 414.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
B = lambda tablo, s, L, z, ondalik, cikis="ss": {  # noqa: E731
    "table": tablo, "std_column": s, "lead_time_column": L, "z_column": z, "output_column": cikis,
    "decimals": ondalik}
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731
SLZ = ["s", "L", "z"]
SLZO = ["s", "L", "z", "ss"]
B3 = lambda satirlar, ondalik: B(T(SLZ, satirlar), "s", "L", "z", ondalik)  # noqa: E731
S3 = lambda satirlar, sonuclar: SONUC(SLZO, EK(satirlar, sonuclar))  # noqa: E731

O1_SUT = ["urun", "sigma", "tedarik", "z", "not"]
O1_SAT = [["A", "20", "4", "1.65", ""], ["B", "35.5", "7", "1.28", "x"], ["C", "12", "0", "2.33", ""],
          ["D", "50", "9", "0", ""], ["E", "8.4", "2.5", "1.96", ""]]


def o1(satirlar=None, **degis):
    girdi = B(T(O1_SUT, satirlar or O1_SAT), "sigma", "tedarik", "z", 2, "emniyet_stoku")
    girdi.update(degis)
    return girdi


def o1_hucre(satir, sutun, deger):
    satirlar = [list(s) for s in O1_SAT]
    satirlar[satir][O1_SUT.index(sutun)] = deger
    return o1(satirlar)


O2_SAT = [["5", "0.25", "1"], ["5", "9", "1.5"], ["10", "3", "2.05"], ["-0", "16", "2"]]
KESIN = [["10", "1", "1.645"], ["12.5", "16", "2"], ["3.2", "0.25", "1.28"], ["40", "2.25", "2.326"],
         ["7", "0.01", "3"], ["15", "100", "1.04"]]
IRR = [["20", "2", "1.645"], ["100", "5", "2.054"], ["0.75", "10", "1.282"], ["18", "0.5", "1.751"],
       ["250", "3", "2.576"], ["6", "12.5", "0.674"]]
SEKIZ = [["1", "2", "1"], ["3", "7", "1"], ["2.5", "0.5", "1.96"], ["12", "30", "2.33"]]
SIFIR = [["0", "4", "1.65"], ["20", "0", "1.65"], ["20", "4", "0"], ["0.00000001", "1", "1"],
         ["1", "0.00000001", "1"], ["1", "1", "0.00000001"]]
BUYUK = [[N, "1", "1"], [N + ".4", "1", "1"], [H31, "2", "1"], ["1", "1", N], [N, "0.25", "2"]]
HUCRE32 = [["0" * 30 + "20", "0" * 31 + "4", "0" * 31 + "1.65"]]
KESIR8 = [["1.12345678", "1.00000000", "2.00000001"], ["0.00000003", "0.00000004", "0.50000000"]]
YARI = [["0.125", "1", "1"], ["0.0625", "4", "1"], ["2.5", "0.01", "0.5"], ["0.005", "1", "1"], ["0.025", "1", "1"],
        ["0.12499999", "1", "1"]]
ELLI = [[S1, "0.00000001", ZE], [S2, "0.00000001", ZE]]
EKSI0 = [["-0", "4", "1.65"], ["20", "-0", "1.65"], ["20", "4", "-0"]]
ESIT = [["020", "04", "1.650"], ["20.00000000", "4.0", "01.65"], ["0035.5", "7.00", "1.28"]]
AD_SUT = ["z", "SS", "σ gün", " L ", "Z"]
AD_SAT = [["1.65", "eski", "20", "4", "x"], ["2", "", "10", "9", "-5"]]
TEK_SUT = ["urun", "sigma", "L", "z", "aciklama"]
TEK_SAT = [["A", "10", "2", "1.645", "abc"], ["A", "10", "2", "1.645", "abc"], ["A", "10", "2", "1.645", "1e3"],
           ["B", "10", "2", "1.645", ""], ["C", "7.5", "3", "2.33", " 5"]]
YUZDE = [["2", "4", "95"], ["1", "1", "99.9"], ["3", "2", "97.5"]]

VEKTORLER = [
    # bölümler
    {"id": "contract-example-1", "case": "typical", "covers": ["contract-example"], "oracle": "contract-example",
     "input": o1(),
     "expected": SONUC(O1_SUT + ["emniyet_stoku"], EK(O1_SAT, ["66.00", "120.22", "0.00", "0.00", "26.03"]))},
    {"id": "exact-sqrt", "case": "typical", "covers": ["exact-sqrt"], "oracle": "exact-sqrt",
     "input": B3(KESIN, 2), "expected": S3(KESIN, ["16.45", "100.00", "2.05", "139.56", "2.10", "156.00"])},
    {"id": "irrational-sqrt", "case": "typical", "covers": ["irrational-sqrt"], "oracle": "irrational-sqrt",
     "input": B3(IRR, 3), "expected": S3(IRR, ["46.528", "459.288", "3.041", "22.287", "1115.441", "14.298"])},
    # sınırlar
    {"id": "contract-example-2", "case": "boundary",
     "covers": ["column-name-forms", "decimals-range", "half-up-tie", "negative-zero"], "oracle": "half-up-tie",
     "input": B(T(SLZ, O2_SAT), "s", "L", "z", 0, " "),
     "expected": SONUC(SLZ + [" "], EK(O2_SAT, ["3", "23", "36", "0"]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": B3(SEKIZ, 8), "expected": S3(SEKIZ, ["1.41421356", "7.93725393", "3.46482323", "153.14322708"])},
    {"id": "decimals-nine-no-rows", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": B(T(SLZ, []), "s", "L", "z", 9, " ")},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": o1(decimals=-1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": o1(decimals="2")},
    {"id": "zero-inputs", "case": "boundary", "covers": ["zero-inputs"], "oracle": "zero-inputs",
     "input": B3(SIFIR, 8),
     "expected": S3(SIFIR, ["0.00000000", "0.00000000", "0.00000000", "0.00000001", "0.00010000", "0.00000001"])},
    {"id": "sigma-negative-tiny", "case": "invalid", "covers": ["zero-inputs"], "oracle": "sozlesme",
     "input": o1_hucre(0, "sigma", "-0.00000001")},
    {"id": "lead-time-negative-tiny", "case": "invalid", "covers": ["zero-inputs"], "oracle": "sozlesme",
     "input": o1_hucre(2, "tedarik", "-0.00000001")},
    {"id": "z-negative-tiny", "case": "invalid", "covers": ["zero-inputs"], "oracle": "sozlesme",
     "input": o1_hucre(3, "z", "-0.00000001")},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": B3(BUYUK, 0), "expected": S3(BUYUK, [N, N, "70710678118654752440084436210485", N, N])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B3([[U31, "1", "10"]], 0)},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": B3([[N + ".5", "1", "1"]], 0)},
    {"id": "cell-integer-digits", "case": "boundary", "covers": ["cell-integer-digits", "equal-decimal-forms"],
     "oracle": "cell-integer-digits", "input": B3(HUCRE32, 2), "expected": S3(HUCRE32, ["66.00"])},
    {"id": "cell-integer-digits-over", "case": "invalid", "covers": ["cell-integer-digits"], "oracle": "sozlesme",
     "input": B3([["0" * 31 + "20", "4", "1.65"]], 2)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": B3(KESIR8, 8), "expected": S3(KESIR8, ["2.24691357", "0.00000000"])},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B3([["1.12345678", "1.000000001", "2"]], 8)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(SLZ, []), "s", "L", "z", 0, " "), "expected": SONUC(SLZ + [" "], [])},
    {"id": "no-rows-output-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(SLZ, []), "s", "L", "z", 0, "z")},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(SLZ, []), "s", "T", "z", 0, " ")},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": B3(YARI, 2), "expected": S3(YARI, ["0.13", "0.13", "0.13", "0.01", "0.03", "0.12"])},
    {"id": "fifty-digit-rounding", "case": "edge", "covers": ["fifty-digit-rounding"],
     "oracle": "fifty-digit-rounding", "input": B3(ELLI, 0), "expected": S3(ELLI, [M1[:-1] + "8", M2])},
    {"id": "negative-zero", "case": "edge", "covers": ["negative-zero"], "oracle": "negative-zero",
     "input": B3(EKSI0, 2), "expected": S3(EKSI0, ["0.00", "0.00", "0.00"])},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": B3(ESIT, 2), "expected": S3(ESIT, ["66.00", "66.00", "120.22"])},
    {"id": "column-name-forms", "case": "edge", "covers": ["column-name-forms"], "oracle": "column-name-forms",
     "input": B(T(AD_SUT, AD_SAT), "σ gün", " L ", "z", 2, "ss"),
     "expected": SONUC(AD_SUT + ["ss"], EK(AD_SAT, ["66.00", "60.00"]))},
    {"id": "duplicate-rows", "case": "edge", "covers": ["duplicate-rows", "unnamed-columns-ignored"],
     "oracle": "duplicate-rows", "input": B(T(TEK_SUT, TEK_SAT), "sigma", "L", "z", 1, "ss"),
     "expected": SONUC(TEK_SUT + ["ss"], EK(TEK_SAT, ["23.3", "23.3", "23.3", "23.3", "30.3"]))},
    {"id": "percent-like-z", "case": "edge", "covers": ["percent-like-z"], "oracle": "percent-like-z",
     "input": B3(YUZDE, 0), "expected": S3(YUZDE, ["380", "100", "414"])},
    # önkoşullar ve şema (sözleşme örneği 4'ten tek değişiklik)
    {"id": "sigma-empty", "case": "invalid", "oracle": "sozlesme", "input": o1_hucre(1, "sigma", "")},
    {"id": "sigma-padded", "case": "invalid", "oracle": "sozlesme", "input": o1_hucre(0, "sigma", " 20")},
    {"id": "lead-time-unit", "case": "invalid", "oracle": "sozlesme", "input": o1_hucre(1, "tedarik", "7 gün")},
    {"id": "z-percent-sign", "case": "invalid", "oracle": "sozlesme", "input": o1_hucre(0, "z", "%95")},
    {"id": "z-exponent", "case": "invalid", "oracle": "sozlesme", "input": o1_hucre(4, "z", "1e0")},
    {"id": "same-column", "case": "invalid", "oracle": "sozlesme", "input": o1(lead_time_column="sigma")},
    {"id": "unknown-z-column", "case": "invalid", "oracle": "sozlesme", "input": o1(z_column="Z")},
    {"id": "output-exists", "case": "invalid", "oracle": "sozlesme", "input": o1(output_column="not")},
    {"id": "output-empty", "case": "invalid", "oracle": "sozlesme", "input": o1(output_column="")},
    {"id": "missing-z-column", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in o1().items() if k != "z_column"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": o1(service_level="0.95")},
]
