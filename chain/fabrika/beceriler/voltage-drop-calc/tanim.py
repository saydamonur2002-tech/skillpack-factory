from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "voltage-drop-calc"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the voltage drop of each single-phase or balanced three-phase line with the simple resistive "
            "formula k*I*L*cos(phi)/(kappa*S), in volts and as percent of nominal voltage, as two new columns.")
GOVDE = (
    "Her satırda (bir hat) akım, tek yön hat uzunluğu, kesit, iletkenlik, güç faktörü ve sistem tipinden gerilim "
    "düşümünü volt ve nominal gerilime oranla yüzde olarak hesaplar; `drop_v_column` ve ardından "
    "`drop_percent_column` adıyla tablonun sonuna ekler. Diğer sütunlar, hücreleri ve satır sırası değişmez.\n\n"
    "Formül (basitleştirilmiş): ΔU = k · I · L · cosφ / (κ · S); k = 2 (`1ph`), k = √3 (`3ph`). Hat reaktansı "
    "yok sayılır (X = 0); κ sabittir (sıcaklık etkisi yok, gömülü değer yok); L tek yön uzunluktur; üç fazda yük "
    "dengelidir. Yüzde = ΔU · 100 / Un; Un tek fazda faz-nötr, üç fazda hat-hat gerilimidir (eşleşme "
    "denetlenmez). Birimler: I amper, L metre, S mm², κ m/(Ω·mm²), cosφ 0–1 kesri, Un volt; dönüşüm yoktur.\n\n"
    "Girdi: `table`, `current_column`, `length_column`, `section_column`, `conductivity`, `power_factor`, "
    "`system`, `nominal_voltage`, `drop_v_column`, `drop_percent_column`, `v_decimals`, `percent_decimals` "
    "(on ikisi de zorunlu, başka alan yok). Dört kaynak nesnesinin her biri tam olarak `{\"column\": ad}` ya da "
    "`{\"constant\": değer}` taşır; sabitler JSON metnidir.\n\n"
    "Değerler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır): I ≥ 0, L ≥ 0, "
    "S > 0, κ > 0, 0 < cosφ ≤ 1, Un > 0. Sistem birebir `1ph` ya da `3ph` (harf duyarlı, kırpma yok). Sabitler "
    "ve `v_decimals`, `percent_decimals` (0–8 JSON tam sayısı) satır olmasa da doğrulanır.\n\n"
    "Hesap: Python `decimal`, bağlam prec=50 yarımda çift; k = √3 50 anlamlı basamak; sıra k·I, ·L, ·cosφ, "
    "κ·S, bölme; yüzde 50 basamaklı ΔU'dan (yuvarlanmış ΔU'dan değil). Son adımda tek yuvarlama `half_up` (tam "
    "yarıda sıfırdan uzağa), değerler tam istenen kesir basamağıyla yazılır (0 ise nokta yok); `-0` ve üs "
    "gösterimi yazılmaz. Yuvarlanmış ΔU ya da yüzdenin tam kısmı 32 basamağı aşarsa girdi geçersizdir. Yüzde "
    "100'ü aşabilir; sınır denetimi yapılmaz.\n\n"
    "Önkoşullar: sütun olarak verilen bütün adlar birbirinden farklıdır ve tabloda vardır; iki çıkış adı "
    "birbirinden farklıdır ve tabloda yoktur; her satır başlık genişliğindedir; ad eşleşmesi birebirdir. Adı "
    "geçmeyen sütunlar denetlenmez. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. Satırsız "
    "tablo: yalnız iki sütun adı eklenir.")
_SUTUN = {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}}
_SAYI = {"oneOf": [_SUTUN, {"type": "object", "additionalProperties": False, "required": ["constant"],
                            "properties": {"constant": {"type": "string", "pattern": ONDALIK}}}]}
_BASAMAK = {"type": "integer", "minimum": 0, "maximum": 8}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "current_column", "length_column", "section_column", "conductivity", "power_factor",
                 "system", "nominal_voltage", "drop_v_column", "drop_percent_column", "v_decimals",
                 "percent_decimals"],
    "description": "Hat tablosu, akım/uzunluk/kesit sütunları, iletkenlik, güç faktörü, sistem ve nominal gerilim "
                   "kaynakları (sütun ya da sabit), iki çıkış sütun adı ve iki kesir basamağı.",
    "properties": {
        "table": TABLO, "current_column": SUTUN_ADI, "length_column": SUTUN_ADI, "section_column": SUTUN_ADI,
        "conductivity": _SAYI, "power_factor": _SAYI, "nominal_voltage": _SAYI,
        "system": {"oneOf": [_SUTUN, {"type": "object", "additionalProperties": False, "required": ["constant"],
                                      "properties": {"constant": {"enum": ["1ph", "3ph"]}}}]},
        "drop_v_column": SUTUN_ADI, "drop_percent_column": SUTUN_ADI,
        "v_decimals": _BASAMAK, "percent_decimals": _BASAMAK,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["single-phase", "source-column", "source-constant", "three-phase"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows", "positive-conductivity-voltage",
            "positive-section", "power-factor-range", "system-exact", "zero-current-length"]
UCLAR = ["decimal-forms", "duplicate-rows", "half-up-tie", "name-matching", "negative-zero", "not-a-tie",
         "percent-from-unrounded", "percent-over-100", "sqrt3-digits", "unchecked-columns"]
KAPSAM = {
    "single-phase": "`1ph` satırları: k = 2 (gidiş + dönüş), yüzde faz-nötr Un'a oranlanır.",
    "three-phase": "`3ph` satırları: k = √3 (50 anlamlı basamak), yüzde hat-hat Un'a oranlanır.",
    "source-column": "İletkenlik, güç faktörü, sistem ya da nominal gerilim aynı satırdaki sütundan okunur.",
    "source-constant": "İletkenlik, güç faktörü, sistem ya da nominal gerilim bütün satırlar için sabit metin.",
    "decimals-range": "`v_decimals` ve `percent_decimals` 0 (nokta yazılmaz) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "power-factor-range": "cosφ `1`, `1.0`, `1.00000000` ve `0.00000001` geçerli; `1.00000001` hücresi ve sabit "
                          "`0` INVALID_INPUT.",
    "positive-section": "S = `0.00000001` geçerli; S = `0` hücresi INVALID_INPUT.",
    "positive-conductivity-voltage": "κ ve Un sabiti `0.00000001` geçerli; Un hücresi `0` ve κ sabiti `0` "
                                     "(satırsız tabloda da) INVALID_INPUT.",
    "zero-current-length": "I = 0 ya da L = 0 geçerli ve sonuç `0.00`; I ya da L `-0.00000001` INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı ΔU ve yüzde geçerli; yuvarlamayla 10^32'ye ulaşan ΔU ya da 10^32 olan "
                          "yüzde INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücre kesin kullanılır; 9 kesir basamaklı hücre INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız iki sütun adı eklenir; sabit κ `0` ya da tabloda var olan çıkış adı yine "
               "INVALID_INPUT.",
    "system-exact": "Sistem hücresi birebir `1ph` ya da `3ph`; sonda boşluklu `1ph ` INVALID_INPUT.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: ΔU `0.005` → `0.01`, `0.025` → `0.03`; yüzde `0.125` → `0.13`, "
                   "`0.625` → `0.63`.",
    "percent-from-unrounded": "Yüzde 50 basamaklı ΔU'dan hesaplanır: ΔU `0.625` `v_decimals` 0 ile `1` yazılırken "
                              "yüzde `0.63` olur, `1.00` değil.",
    "negative-zero": "I ya da L `-0` olan satırda ΔU ve yüzde `0.00` yazılır, `-0.00` değil; sıfıra yuvarlanan "
                     "pozitif çok küçük değer de `0.00`.",
    "decimal-forms": "`016`, `16.000`, `0030`, `2.50` ve sabit `056`, `1.0`, `0230` sayısal değeriyle kullanılır; "
                     "hücreler olduğu gibi kalır.",
    "duplicate-rows": "Birebir aynı satırlar tekilleştirilmez, her biri ayrı ve aynı biçimde hesaplanır.",
    "unchecked-columns": "Adı geçmeyen sütunlardaki boş, `abc`, `1e3`, `x` hücreleri denetlenmez ve aynen taşınır.",
    "name-matching": "Ad eşleşmesi birebir: `I` ile `i` farklı sütundur, yalnız boşluk `\" \"` geçerli bir addır, "
                     "çıkış adları `DU` ve `du` birbirinden farklıdır.",
    "sqrt3-digits": "Bütün çarpanlar 1 olan üç fazlı hat: ΔU = √3 → `1.73205081`, yüzde `173.20508076` (8 basamak).",
    "not-a-tie": "Yarıya çok yakın ama yarı olmayan değerler (`0.62499999`, `0.62500001`, 2/3) en yakına.",
    "percent-over-100": "Yüzde 100'ü aşabilir (`20000.00`); sınır denetimi yapılmaz.",
}
ORNEK_GECERLI = "mixed-system-column"
ORNEK_GECERSIZ = "section-zero"
OGRETI = ("Gerilim düşümü yalnız direnç terimiyle hesaplanır: ΔU = k·I·L·cosφ/(κ·S), tek fazda k = 2, üç fazda "
          "k = √3; reaktans yok sayılır. Ara hesaplar 50 anlamlı basamakta yapılır, yüzde yuvarlanmamış ΔU'dan "
          "türetilir ve iki değer yalnız sonda bir kez yarımda sıfırdan uzağa yuvarlanır. Tek bir geçersiz hücre "
          "(sıfır kesit, 1'i aşan güç faktörü, `3PH` gibi sistem adı) bütün girdiyi geçersiz kılar.")
KAYNAK = ("Formül: iletken direnci R = L/(κ·S) ve Ohm yasası (NAVEDTRA 14173, NEETS Module 1; ABD hükümeti belgesi, "
          "kamu malı) ile dengeli üç fazda hat-hat geriliminin faz geriliminin √3 katı olması; telifli standart "
          "tablosu kullanılmadı. Beklenen değerler beceri koşusundan önce elle hesaplandı (kesir ve uzun bölme; √3 "
          "= 1.7320508075688772935…); yalnız aritmetik denetimi için sözleşmedeki adımlar `decimal` ile ayrıca "
          "yürütüldü (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: ΔU = k·I·L·cosφ/(κ·S) (k = 2 tek faz, k = √3 = 1.7320508075688772935… üç faz), yüzde =
ΔU·100/Un. Kesir basamağına son adımda bir kez `half_up` (tam yarıda sıfırdan uzağa). Tek fazlı değerler kesin
kesirdir; üç fazlılarda √3'ün ilk 20 basamağı yuvarlama kararını vermeye yeter (hiçbiri yarıya 10^-12'den
yakın değildir). Sözleşmedeki 50 basamaklı adımlar ayrıca `decimal` ile yürütülüp aynı sonuçlar görüldü.

Yorumlar (sözleşmeden türetildi):
- `-0` sıfırdır (ortak ondalık kuralı); I ≥ 0 ve L ≥ 0 olduğundan `-0` akım ya da uzunluk geçerlidir ve sonuç
  `0.00` yazılır (sözleşme: `-0` yazılmaz).
- Ad eşleşmesi birebir olduğundan `DU` ile `du` farklı çıkış adlarıdır; `I` sütunu adı geçmiyorsa (akım `i`
  sütunundan okunuyorsa) hücreleri denetlenmez.

Not (vektör yazılmadı): `v_decimals` ya da `percent_decimals` için JSON `2.0` sözleşmede geçersizdir, ancak
vectors.json JCS ile yazıldığından `2.0` → `2` olur ve girdi geçerli hâle gelir; bu yüzden vektör yok.
Yinelenen JSON anahtarı (`INVALID_JSON`) Python sözlüğüyle yazılamadığından vektör yok.

## mixed-system-column
Sözleşme Örnek 1 (κ sabit 56; sistem, cosφ, Un sütundan; 2/2 basamak).
A 1ph: 2·16·30·1/(56·2.5) = 960/140 = 48/7 = 6.857142… → 6.86; yüzde 685.714285…/230 = 2.981366… → 2.98.
B 3ph: √3·100·50·0.85/(56·25) = √3·4250/1400 = √3·3.0357142857… = 5.258011380… → 5.26;
yüzde 525.801138…/400 = 1.314502845… → 1.31.
C 3ph: √3·63·120·0.9/(56·16) = √3·6804/896 = √3·7.59375 = 13.152760819… → 13.15; yüzde 3.288190204… → 3.29.
D: I = 0 → 0.00, 0.00.

## three-phase-kappa-column
Sözleşme Örnek 2 (3ph, cosφ 0.8, Un 400 sabit; κ sütundan; 2/1 basamak).
Al: √3·32·85.5·0.8/(35·10) = √3·2188.8/350 = √3·6.253714… = 10.831750878… → 10.83; yüzde 2.7079… → 2.7.
Cu: √3·2188.8/560 = √3·3.908571… = 6.769844299… → 6.77; yüzde 1.6924… → 1.7.
Ana: √3·250·200·0.8/(56·95) = √3·40000/5320 = √3·7.518796… = 13.022938402… → 13.02; yüzde 3.2557… → 3.3.

## single-phase-constants
Sözleşme Örnek 3 (1ph, κ 56, cosφ 1, Un 250; 2/1 basamak).
1: 2·10·7/(56·4) = 140/224 = 0.625 tam yarı → 0.63; yüzde 62.5/250 = 0.25 tam yarı → 0.3.
2: L = 0 → 0.00, 0.0. 3: 2·2.5·14/224 = 70/224 = 0.3125 → 0.31; yüzde 0.125 → 0.1.
`not` sütunundaki boş ve `x` hücreleri denetlenmez.

## all-sources-column
Dört kaynak da sütundan; 3/3 basamak.
P1 1ph κ 56 cosφ 0.9 Un 230: 2·20·25·0.9/(56·4) = 900/224 = 4.017857… → 4.018; yüzde 401.7857…/230 =
1.746894… → 1.747.
P2 3ph κ 35 cosφ 0.8 Un 400: √3·40·60·0.8/(35·10) = √3·1920/350 = √3·5.4857142857… = 9.501535858… → 9.502;
yüzde 950.1535858…/400 = 2.375383964… → 2.375.
P3 1ph κ 56 cosφ 1 Un 230: 2·10·100/(56·2.5) = 2000/140 = 14.285714… → 14.286; yüzde 1428.5714…/230 =
6.211180… → 6.211.

## decimals-range
`v_decimals` 0, `percent_decimals` 0, Örnek 1 satırları: A 6.857… → 7, 2.981… → 3; B 5.258… → 5, 1.3145… → 1;
C 13.152… → 13, 3.288… → 3; D 0 → 0, 0. Nokta yazılmaz.
8/8, Örnek 1'in A, B, C satırları: A 48/7 = 6.85714285|714… → 6.85714286; yüzde 2.98136645|96273… → 2.98136646.
B 5.25801138|01198… → 5.25801138; yüzde 1.31450284|50299… → 1.31450285.
C 13.15276081|99761… → 13.15276082; yüzde 3.28819020|49940… → 3.28819020.
`v_decimals` 9 ve `percent_decimals` -1 aralık dışı → INVALID_INPUT.

## power-factor-range
1ph, κ 50, Un 100, 8/8; I 10, L 10, S 1: ΔU = 2·10·10·cosφ/50 = 4·cosφ, yüzde = 4·cosφ·100/100 = 4·cosφ.
cosφ `1`, `1.0`, `1.00000000` → 4.00000000, 4.00000000. cosφ `0.00000001` → 0.00000004, 0.00000004.
Hemen dışı: `1.00000001` hücresi (> 1) ve sabit `0` (cosφ > 0 değil) → INVALID_INPUT.

## positive-section
1ph, κ 1, cosφ 1, Un 1000000, 2/2; I 1, L 1, S 0.00000001: ΔU = 2/0.00000001 = 200000000 → 200000000.00;
yüzde 200000000·100/1000000 = 20000 → 20000.00 (100'ü aşar, geçerli). Hemen dışı: S `0` → INVALID_INPUT.

## positive-conductivity-voltage
1ph, cosφ 1, κ sabit 0.00000001, Un sabit 0.00000001, 2/2; I 1, L 1, S 1: ΔU = 2/0.00000001 = 200000000 →
200000000.00; yüzde 200000000·100/0.00000001 = 2·10^18 → 2000000000000000000.00.
Hemen dışı: Örnek 1'de D satırının Un hücresi `0` → INVALID_INPUT; satırsız tabloda κ sabiti `0` →
INVALID_INPUT.

## zero-current-length
3ph, κ 56, cosφ 0.9, Un 400, 2/2. I 0 → 0.00, 0.00; L 0 → 0.00, 0.00; I 0.00000001, L 50, S 10:
√3·0.00000001·50·0.9/560 = 0.00000000139… → 0.00, yüzde 0.000000000348… → 0.00.
Hemen dışı: I `-0.00000001` ya da L `-0.00000001` → INVALID_INPUT.

## integer-digits-max
N = 32 dokuz. 1ph, κ 2, cosφ 1, Un sütundan, 2/2.
Satır 1: I N, L 1, S 1, Un 100: ΔU = 2·N/2 = N → N.00; yüzde N·100/100 = N → N.00 (32 tam basamak, geçerli).
Satır 2: I 10^22, L 1, S 1, Un 0.00000002: ΔU = 10^22 → 10000000000000000000000.00; yüzde
10^24/0.00000002 = 5·10^31 → 50000000000000000000000000000000.00 (32 basamak, geçerli).
Hemen dışı: I N.5 (Un N, 0/0 basamak): ΔU = N.5 tam yarı → N + 1 = 10^32 (33 basamak) → INVALID_INPUT
(yüzde ≈ 100, sorun değil). I 10^22 ve Un 0.00000001: yüzde 10^32 → INVALID_INPUT (ΔU 10^22, sorun değil).
Sözleşme örneği: I ve L N, κ ve S 0.00000001 → ΔU ≈ 2·10^80 → INVALID_INPUT.

## fraction-digits-max
1ph, κ 50, cosφ 1, Un 100, 8/8; I 0.12345678 (8 kesir basamağı), L 100, S 1: ΔU = 2·0.12345678·100/50 =
0.49382712 → 0.49382712; yüzde 0.49382712·100/100 = 0.49382712. Hemen dışı: I `0.123456789` → INVALID_INPUT.

## no-rows
Satırsız, dört kaynak sütundan → columns + [dU, yuzde], rows []. Satırsızken κ sabiti `0` ya da tabloda var
olan `dU` çıkış adı → INVALID_INPUT.

## system-exact
Sistem hücreleri `1ph`, `3ph` geçerli (mixed-system-column, all-sources-column). Örnek 1'de A satırının sistem
hücresi `1ph ` (sonda boşluk) → INVALID_INPUT.

## half-up-tie
1ph, κ 40, cosφ 1, Un 4, 2/2.
I 1, L 1, S 10: ΔU = 2/400 = 0.005 tam yarı → 0.01 (yarımda çift 0.00 verirdi); yüzde 0.5/4 = 0.125 tam yarı →
0.13 (yarımda çift 0.12).
I 1, L 1, S 2: ΔU = 2/80 = 0.025 → 0.03 (yarımda çift 0.02); yüzde 2.5/4 = 0.625 → 0.63 (yarımda çift 0.62).

## percent-from-unrounded
1ph, κ 56, cosφ 1, Un 100, `v_decimals` 0, `percent_decimals` 2.
I 10, L 7, S 4: ΔU = 140/224 = 0.625 → 1; yüzde 62.5/100 = 0.625 → 0.63 (yuvarlanmış ΔU'dan 1.00 çıkardı).
I 39.2, L 1, S 1: ΔU = 78.4/56 = 1.4 → 1; yüzde 140/100 = 1.4 → 1.40 (yuvarlanmış ΔU'dan 1.00).

## negative-zero
κ 56, cosφ 0.00000001, Un 400, sistem sütundan, 2/2.
`-0`, 30, 2.5, 1ph: I = -0 → ΔU -0 → 0.00, yüzde 0.00. 63, `-0`, 16, 3ph: L = -0 → 0.00, 0.00.
0.00000001, 0.00000001, 99999999, 3ph: √3·10^-24/(56·99999999) ≈ 3.09·10^-34 → 0.00; yüzde ≈ 7.7·10^-35 → 0.00.

## decimal-forms
1ph, κ `056` = 56, cosφ `1.0` = 1, Un `0230` = 230, 2/2. Satırlar (I, L, S): 16/30/2.5; 016/0030/2.50;
16.000/30/2.5; 16/30/2.5 (ilk satırın birebir tekrarı). Hepsi 960/140 = 6.857… → 6.86; yüzde 2.981… → 2.98.
Hücreler olduğu gibi kalır; `not` sütunundaki boş, `abc`, `1e3` denetlenmez.

## name-matching
Tablo [I, i, " ", S]; akım `i`, uzunluk `" "`, kesit `S`; 1ph, κ 56, cosφ 1, Un 250, 2/2; çıkış adları `DU`,
`du`. `I` sütunu adı geçmez (`x`, boş hücre denetlenmez).
i 10, L 7, S 4: ΔU = 0.625 → 0.63; yüzde 0.25 → 0.25. i 2.5, L 14, S 4: ΔU = 0.3125 → 0.31; yüzde
31.25/250 = 0.125 → 0.13.

## sqrt3-digits
3ph, I L S κ cosφ Un hepsi 1, 8/8: ΔU = √3 = 1.73205080|7568… → 1.73205081; yüzde = 173.20508075|6887… →
173.20508076.

## not-a-tie
1ph, κ 2, cosφ 1, Un 100, 2/2: ΔU = 2·I·L/(2·S) = I·L/S, yüzde = ΔU.
I 0.62499999 → 0.62, 0.62; I 0.62500001 → 0.63, 0.63; I 1, L 1, S 1.5: 2/3 = 0.666… → 0.67, 0.67.

## percent-over-100
positive-section vektöründe yüzde 20000.00; positive-conductivity-voltage vektöründe 2·10^18.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SUT = lambda ad: {"column": ad}  # noqa: E731
SAB = lambda deger: {"constant": deger}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + list(r) for s, r in zip(satirlar, sonuclar)]  # noqa: E731


def G(tablo, kap=SAB("56"), pf=SAB("1"), sistem=SAB("1ph"), un=SAB("230"), vd=2, pd=2, I="I", L="L", S="S",
      dv="dU", dp="yuzde"):
    return {"table": tablo, "current_column": I, "length_column": L, "section_column": S, "conductivity": kap,
            "power_factor": pf, "system": sistem, "nominal_voltage": un, "drop_v_column": dv,
            "drop_percent_column": dp, "v_decimals": vd, "percent_decimals": pd}


N = "9" * 32
ON22 = "1" + "0" * 22
ILS = ["I", "L", "S"]
ILSO = ILS + ["dU", "yuzde"]
O1C = ["hat", "sistem", "I", "L", "S", "pf", "Un"]
O1R = [["A", "1ph", "16", "30", "2.5", "1", "230"], ["B", "3ph", "100", "50", "25", "0.85", "400"],
       ["C", "3ph", "63", "120", "16", "0.9", "400"], ["D", "1ph", "0", "40", "1.5", "0.95", "230"]]
O1 = lambda satirlar=O1R, **k: G(T(O1C, satirlar), pf=SUT("pf"), sistem=SUT("sistem"), un=SUT("Un"),  # noqa: E731
                                  dv="dU_V", dp="dU_yuzde", **k)
O1S = O1C + ["dU_V", "dU_yuzde"]
DEG = lambda i, j, deger: [[deger if (a, b) == (i, j) else h for b, h in enumerate(r)]  # noqa: E731
                           for a, r in enumerate(O1R)]
O2R = [["Al", "32", "85.5", "10", "35"], ["Cu", "32", "85.5", "10", "56"], ["Ana", "250", "200", "95", "56"]]
O3R = [["10", "7", "4", ""], ["5", "0", "1.5", "x"], ["2.5", "14", "4", ""]]
TUMC = ["devre", "I", "L", "S", "k", "pf", "sys", "U"]
TUMR = [["P1", "20", "25", "4", "56", "0.9", "1ph", "230"], ["P2", "40", "60", "10", "35", "0.8", "3ph", "400"],
        ["P3", "10", "100", "2.5", "56", "1", "1ph", "230"]]
TUM = lambda satirlar: G(T(TUMC, satirlar), kap=SUT("k"), pf=SUT("pf"), sistem=SUT("sys"), un=SUT("U"),  # noqa: E731
                         vd=3, pd=3)
PFC = ILS + ["pf"]
PFR = [["10", "10", "1", "1"], ["10", "10", "1", "1.0"], ["10", "10", "1", "1.00000000"],
       ["10", "10", "1", "0.00000001"]]
PF = lambda satirlar: G(T(PFC, satirlar), kap=SAB("50"), pf=SUT("pf"), un=SAB("100"), vd=8, pd=8)  # noqa: E731
SIF = lambda satirlar: G(T(ILS, satirlar), pf=SAB("0.9"), sistem=SAB("3ph"), un=SAB("400"))  # noqa: E731
BUY = lambda satirlar, vd=2, pd=2: G(T(ILS + ["Un"], satirlar), kap=SAB("2"), un=SUT("Un"), vd=vd, pd=pd)  # noqa: E731
KES = lambda satirlar: G(T(ILS, satirlar), kap=SAB("50"), un=SAB("100"), vd=8, pd=8)  # noqa: E731
KESIT = lambda satirlar: G(T(ILS, satirlar), kap=SAB("1"), un=SAB("1000000"))  # noqa: E731
BICC = ["hat", "I", "L", "S", "not"]
BICR = [["A", "16", "30", "2.5", ""], ["A", "016", "0030", "2.50", "abc"], ["A", "16.000", "30", "2.5", "1e3"],
        ["A", "16", "30", "2.5", ""]]
ADC = ["I", "i", " ", "S"]
ADR = [["x", "10", "7", "4"], ["", "2.5", "14", "4"]]
NZC = ILS + ["sys"]
NZR = [["-0", "30", "2.5", "1ph"], ["63", "-0", "16", "3ph"], ["0.00000001", "0.00000001", "99999999", "3ph"]]
YAKIN = [["0.62499999", "1", "1"], ["0.62500001", "1", "1"], ["1", "1", "1.5"]]

VEKTORLER = [
    # bölümler
    {"id": "mixed-system-column", "case": "typical", "oracle": "mixed-system-column",
     "covers": ["single-phase", "source-column", "source-constant", "system-exact", "three-phase"],
     "input": O1(), "expected": SONUC(O1S, EK(O1R, [("6.86", "2.98"), ("5.26", "1.31"), ("13.15", "3.29"),
                                                   ("0.00", "0.00")]))},
    {"id": "three-phase-kappa-column", "case": "typical", "oracle": "three-phase-kappa-column",
     "covers": ["source-column", "source-constant", "three-phase"],
     "input": G(T(["hat", "I", "L", "S", "kappa"], O2R), kap=SUT("kappa"), pf=SAB("0.8"), sistem=SAB("3ph"),
                un=SAB("400"), pd=1),
     "expected": SONUC(["hat", "I", "L", "S", "kappa", "dU", "yuzde"],
                       EK(O2R, [("10.83", "2.7"), ("6.77", "1.7"), ("13.02", "3.3")]))},
    {"id": "single-phase-constants", "case": "typical", "oracle": "single-phase-constants",
     "covers": ["half-up-tie", "single-phase", "source-constant", "unchecked-columns", "zero-current-length"],
     "input": G(T(ILS + ["not"], O3R), un=SAB("250"), pd=1),
     "expected": SONUC(ILS + ["not", "dU", "yuzde"], EK(O3R, [("0.63", "0.3"), ("0.00", "0.0"), ("0.31", "0.1")]))},
    {"id": "all-sources-column", "case": "typical", "oracle": "all-sources-column",
     "covers": ["single-phase", "source-column", "system-exact", "three-phase"],
     "input": TUM(TUMR),
     "expected": SONUC(TUMC + ["dU", "yuzde"], EK(TUMR, [("4.018", "1.747"), ("9.502", "2.375"),
                                                       ("14.286", "6.211")]))},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": O1(vd=0, pd=0),
     "expected": SONUC(O1S, EK(O1R, [("7", "3"), ("5", "1"), ("13", "3"), ("0", "0")]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": O1(O1R[:3], vd=8, pd=8),
     "expected": SONUC(O1S, EK(O1R[:3], [("6.85714286", "2.98136646"), ("5.25801138", "1.31450285"),
                                        ("13.15276082", "3.28819020")]))},
    {"id": "v-decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": O1(vd=9)},
    {"id": "percent-decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": O1(pd=-1)},
    {"id": "power-factor-limits", "case": "boundary", "covers": ["power-factor-range"], "oracle": "power-factor-range",
     "input": PF(PFR),
     "expected": SONUC(PFC + ["dU", "yuzde"], EK(PFR, [("4.00000000", "4.00000000")] * 3
                                                + [("0.00000004", "0.00000004")]))},
    {"id": "power-factor-over-one", "case": "invalid", "covers": ["power-factor-range"], "oracle": "sozlesme",
     "input": PF([["10", "10", "1", "1"], ["10", "10", "1", "1.00000001"]])},
    {"id": "power-factor-zero-constant", "case": "invalid", "covers": ["power-factor-range"], "oracle": "sozlesme",
     "input": G(T(ILS, [["16", "30", "2.5"]]), pf=SAB("0"))},
    {"id": "section-tiny", "case": "boundary", "covers": ["percent-over-100", "positive-section"],
     "oracle": "positive-section", "input": KESIT([["1", "1", "0.00000001"]]),
     "expected": SONUC(ILSO, [["1", "1", "0.00000001", "200000000.00", "20000.00"]])},
    {"id": "section-zero", "case": "invalid", "covers": ["positive-section"], "oracle": "sozlesme",
     "input": KESIT([["1", "1", "1"], ["1", "1", "0"]])},
    {"id": "conductivity-voltage-tiny", "case": "boundary",
     "covers": ["percent-over-100", "positive-conductivity-voltage"], "oracle": "positive-conductivity-voltage",
     "input": G(T(ILS, [["1", "1", "1"]]), kap=SAB("0.00000001"), un=SAB("0.00000001")),
     "expected": SONUC(ILSO, [["1", "1", "1", "200000000.00", "2000000000000000000.00"]])},
    {"id": "voltage-zero-cell", "case": "invalid", "covers": ["positive-conductivity-voltage"], "oracle": "sozlesme",
     "input": O1(DEG(3, 6, "0"))},
    {"id": "zero-current-length", "case": "boundary", "covers": ["zero-current-length"],
     "oracle": "zero-current-length",
     "input": SIF([["0", "50", "10"], ["25", "0", "10"], ["0.00000001", "50", "10"]]),
     "expected": SONUC(ILSO, [["0", "50", "10", "0.00", "0.00"], ["25", "0", "10", "0.00", "0.00"],
                              ["0.00000001", "50", "10", "0.00", "0.00"]])},
    {"id": "current-negative", "case": "invalid", "covers": ["zero-current-length"], "oracle": "sozlesme",
     "input": SIF([["0", "50", "10"], ["-0.00000001", "50", "10"]])},
    {"id": "length-negative", "case": "invalid", "covers": ["zero-current-length"], "oracle": "sozlesme",
     "input": SIF([["25", "0", "10"], ["25", "-0.00000001", "10"]])},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": BUY([[N, "1", "1", "100"], [ON22, "1", "1", "0.00000002"]]),
     "expected": SONUC(ILS + ["Un", "dU", "yuzde"],
                       [[N, "1", "1", "100", N + ".00", N + ".00"],
                        [ON22, "1", "1", "0.00000002", ON22 + ".00", "5" + "0" * 31 + ".00"]])},
    {"id": "integer-digits-over-drop", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": BUY([[N + ".5", "1", "1", N]], 0, 0)},
    {"id": "integer-digits-over-percent", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": BUY([[ON22, "1", "1", "0.00000001"]])},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": KES([["0.12345678", "100", "1"]]),
     "expected": SONUC(ILSO, [["0.12345678", "100", "1", "0.49382712", "0.49382712"]])},
    {"id": "fraction-digits-over-cell", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": KES([["0.123456789", "100", "1"]])},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": TUM([]), "expected": SONUC(TUMC + ["dU", "yuzde"], [])},
    {"id": "no-rows-zero-constant", "case": "invalid", "covers": ["no-rows", "positive-conductivity-voltage"],
     "oracle": "sozlesme", "input": G(T(ILS, []), kap=SAB("0"))},
    {"id": "no-rows-output-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": G(T(ILS + ["dU"], []))},
    {"id": "system-cell-trailing-space", "case": "invalid", "covers": ["system-exact"], "oracle": "sozlesme",
     "input": O1(DEG(0, 1, "1ph "))},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": G(T(ILS, [["1", "1", "10"], ["1", "1", "2"]]), kap=SAB("40"), un=SAB("4")),
     "expected": SONUC(ILSO, [["1", "1", "10", "0.01", "0.13"], ["1", "1", "2", "0.03", "0.63"]])},
    {"id": "percent-from-unrounded", "case": "edge", "covers": ["percent-from-unrounded"],
     "oracle": "percent-from-unrounded",
     "input": G(T(ILS, [["10", "7", "4"], ["39.2", "1", "1"]]), un=SAB("100"), vd=0, pd=2),
     "expected": SONUC(ILSO, [["10", "7", "4", "1", "0.63"], ["39.2", "1", "1", "1", "1.40"]])},
    {"id": "negative-zero", "case": "edge", "covers": ["negative-zero"], "oracle": "negative-zero",
     "input": G(T(NZC, NZR), pf=SAB("0.00000001"), sistem=SUT("sys"), un=SAB("400")),
     "expected": SONUC(NZC + ["dU", "yuzde"], EK(NZR, [("0.00", "0.00")] * 3))},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms", "duplicate-rows", "unchecked-columns"],
     "oracle": "decimal-forms",
     "input": G(T(BICC, BICR), kap=SAB("056"), pf=SAB("1.0"), un=SAB("0230")),
     "expected": SONUC(BICC + ["dU", "yuzde"], EK(BICR, [("6.86", "2.98")] * 4))},
    {"id": "name-matching", "case": "edge", "covers": ["name-matching", "unchecked-columns"],
     "oracle": "name-matching",
     "input": G(T(ADC, ADR), un=SAB("250"), I="i", L=" ", dv="DU", dp="du"),
     "expected": SONUC(ADC + ["DU", "du"], EK(ADR, [("0.63", "0.25"), ("0.31", "0.13")]))},
    {"id": "sqrt3-digits", "case": "edge", "covers": ["sqrt3-digits", "three-phase"], "oracle": "sqrt3-digits",
     "input": G(T(ILS, [["1", "1", "1"]]), kap=SAB("1"), sistem=SAB("3ph"), un=SAB("1"), vd=8, pd=8),
     "expected": SONUC(ILSO, [["1", "1", "1", "1.73205081", "173.20508076"]])},
    {"id": "not-a-tie", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie",
     "input": G(T(ILS, YAKIN), kap=SAB("2"), un=SAB("100")),
     "expected": SONUC(ILSO, EK(YAKIN, [("0.62", "0.62"), ("0.63", "0.63"), ("0.67", "0.67")]))},
    # şema ve önkoşullar
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in O1().items() if k != "percent_decimals"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**O1(), "reactance": "0.08"}},
    {"id": "conductivity-both-fields", "case": "invalid", "oracle": "sozlesme",
     "input": O1(kap={"column": "pf", "constant": "56"})},
    {"id": "same-column-twice", "case": "invalid", "oracle": "sozlesme", "input": O1(L="I")},
    {"id": "drop-columns-equal", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(ILS, [["16", "30", "2.5"]]), dv="dU", dp="dU")},
    {"id": "cell-not-decimal", "case": "invalid", "oracle": "sozlesme", "input": O1(DEG(0, 2, "16A"))},
]
