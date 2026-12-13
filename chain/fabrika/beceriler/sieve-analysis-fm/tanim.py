from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "sieve-analysis-fm"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute retained, cumulative retained and passing percentages per sieve and the fineness modulus over "
            "a requested sieve list, exactly, from retained masses per specimen in the shared table.")
GOVDE = (
    "Numune başına elek açıklığı ve elek üstünde kalan kütle satırlarından her elek için kalan yüzdeyi, kümülatif "
    "kalan yüzdeyi ve geçen yüzdeyi, istekte verilen elek listesinden de incelik modülünü (FM) hesaplar ve yeni bir "
    "tablo döndürür. Kaynak: Abrams (1918) incelik modülü tanımı ve CRD-C 104; elek serisi gömülü değildir.\n\n"
    "Girdi: `table`, `specimen_column` (isteğe bağlı; yoksa bütün tablo tek numunedir; `null` geçersiz), "
    "`sieve_column`, `mass_column`, `fm_sieves` (en az 1 öğe, ondalık metin, > 0, sayısal değerce farklı), "
    "`percent_decimals` ve `fm_decimals` (JSON tam sayısı, 0–8); başka alan yoktur.\n\n"
    "- Açıklık ve kütle ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır) ve ≥ 0. "
    "Açıklık 0 (`0`, `0.0`, `-0`) tavadır; numune başına en çok bir tava. Bir numunede sayısal değerce aynı "
    "açıklık iki kez bulunamaz. Numune kimliği boş olmayan herhangi bir metindir; eşitlik birebir dizgi "
    "eşitliğidir.\n"
    "- Numune başına toplam kütle M (tava dahil bütün satırlar) > 0 olmalıdır. Her `fm_sieves` açıklığı her "
    "numunede bir elek satırı olarak bulunmalıdır.\n"
    "- Hesap (kesin): `retained_pct` = m / M × 100; `cumulative_retained_pct` C(d) = açıklığı ≥ d olan satırların "
    "kütle toplamı / M × 100 (tavada 100); `passing_pct` = 100 − C(d); `fineness_modulus` = Σ C(d), d ∈ "
    "`fm_sieves`, / 100, numunenin her satırına aynı değer. FM ve geçen yüzde yuvarlanmamış C'den hesaplanır.\n"
    "- Yüzdeler `percent_decimals`, FM `fm_decimals` kesir basamağına, kesin değerden bir kez ve bağımsız olarak "
    "`half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve tam basamakla yazılır (0 ise nokta yok); `-0` yazılmaz.\n"
    "- Çıkış sütunları: `specimen_column` (verilmişse), `sieve_column`, `mass_column`, `retained_pct`, "
    "`cumulative_retained_pct`, `passing_pct`, `fineness_modulus`. Kimlik, açıklık ve kütle hücreleri aynen "
    "kopyalanır. Numuneler ilk görüldükleri sırayla, her numunenin satırları bitişik ve açıklığa göre sayısal "
    "azalan (tava en sonda). Adı geçmeyen sütunlar düşer.\n\n"
    "Önkoşullar: adı verilen sütunlar tabloda vardır ve birbirinden farklıdır; sabit dört çıkış adından biri "
    "verilen sütun adlarından birine eşitse girdi geçersizdir. Satırsız tablo: satırsız sonuç; alanlar yine "
    "denetlenir. Kurala uymayan tek bir hücre, alan ya da numune bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "sieve_column", "mass_column", "fm_sieves", "percent_decimals", "fm_decimals"],
    "description": "Elek tablosu, isteğe bağlı numune sütunu, açıklık ve kalan kütle sütunları, FM elek listesi "
                   "ve iki kesir basamağı.",
    "properties": {
        "table": TABLO, "specimen_column": SUTUN_ADI, "sieve_column": SUTUN_ADI, "mass_column": SUTUN_ADI,
        "fm_sieves": {"type": "array", "minItems": 1, "items": {"type": "string", "pattern": ONDALIK}},
        "percent_decimals": {"type": "integer", "minimum": 0, "maximum": 8},
        "fm_decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["multi-specimen", "single-specimen"]
SINIRLAR = ["decimals-range", "fm-sieves-presence", "fraction-digits-max", "integer-digits-max", "no-rows",
            "pan-row", "total-mass-positive"]
UCLAR = ["column-order", "equal-decimal-forms", "fixed-name-collision", "fm-from-exact", "half-up-tie",
         "independent-rounding", "row-order", "specimen-identity"]
KAPSAM = {
    "single-specimen": "`specimen_column` yok: bütün tablo tek numune; sırasız satırlar, tavalı, yedi FM eleği.",
    "multi-specimen": "İki numune iç içe; biri tavasız, biri tavalı; `9.50` ile `9.5` sayısal eşleşir; adı "
                      "geçmeyen sütun düşer.",
    "decimals-range": "`percent_decimals` ve `fm_decimals` 0 (noktasız) ve 8 geçerli; -1, 9 ve metin `\"1\"` "
                      "INVALID_INPUT.",
    "fm-sieves-presence": "FM listesi numunedeki eleklerin alt kümesi olabilir (diğer elekler yüzdelere girer); "
                          "bir numunede eksik FM eleği, yalnız tavası olan numune INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı kütle ve açıklık (`0.00000001`) geçerli; 9 kesir basamaklı kütle "
                           "INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı açıklık, kütle ve FM eleği geçerli ve kesin hesaplanır; 33 basamaklı "
                          "kütle INVALID_INPUT.",
    "no-rows": "Satırsız tablo: sütunlar yazılır, satır yok; boş, `0` içeren, yinelenen ya da sayı tipli "
               "`fm_sieves`, `percent_decimals` 9 ve ad çakışması yine INVALID_INPUT.",
    "pan-row": "Tava `-0` biçiminde de tavadır ve aynen kopyalanır, en küçük elek `0.00000001`'in altına dizilir; "
               "iki tava, `-0.00000001` ve `pan` açıklığı INVALID_INPUT.",
    "total-mass-positive": "M = 0.00000001 (en küçük pozitif) geçerli; kütle `-0` sıfırdır; bütün kütleleri sıfır "
                           "olan numune ve `-0.00000001` kütle INVALID_INPUT.",
    "half-up-tie": "Tam yarı sıfırdan uzağa: 12.5 → `13`, 87.5 → `88`, 1.625 → `1.63`, 25.25 → `25.3`.",
    "independent-rounding": "Kümülatif ile geçenin, kalanların toplamının yuvarlanmış hâli 100'den farklı "
                            "olabilir (13 + 88 = 101).",
    "fm-from-exact": "FM yuvarlanmamış C'lerden: dört 0.4 C → kesin FM 1.016 → `1.02`; yuvarlanmış C'lerden 1.00 "
                     "çıkardı.",
    "column-order": "Girdi sütun sırası kütle, başka, açıklık olsa da çıkış sırası açıklık, kütle, dört sabit ad.",
    "equal-decimal-forms": "`04.75`, `02.360`, `00`, `060` sayısal değerleriyle; FM `4.750` satırdaki `04.75` "
                           "ile eşleşir; hücreler aynen kalır.",
    "fixed-name-collision": "Sabit ad verilen sütunlardan birine eşitse geçersiz; tablodaki adı geçmeyen "
                            "`retained_pct` sütunu ve `Passing_pct`, `\" \"` adları geçerli.",
    "row-order": "Açıklık sayısal azalan (10 > 9.5 > 4.75 > 2.36 > 0.075), metin sırası değil; tava en sonda.",
    "specimen-identity": "`s1`, `S1`, `\" \"`, `1`, `1.0` beş ayrı numune; ilk görülme sırasıyla.",
}
ORNEK_GECERLI = "single-specimen"
ORNEK_GECERSIZ = "total-mass-zero"
OGRETI = ("Her numunede satırlar açıklığa göre azalan dizilir; kümülatif kalan, o elek ve daha iri eleklerde kalan "
          "kütlenin toplam kütleye oranıdır, geçen ise 100 eksiğidir. İncelik modülü istenen eleklerin kesin "
          "kümülatif yüzdeleri toplamının yüzde biridir. Bütün değerler kesin hesaplanır ve yalnız sonda, her biri "
          "ayrı ayrı yarımda sıfırdan uzağa yuvarlanır.")
KAYNAK = ("İncelik modülü ve elek yüzdeleri: D. A. Abrams, \"Design of Concrete Mixtures\", Lewis Institute "
          "Bulletin 1 (1918) ve US Army Corps of Engineers CRD-C 104 tanımları (kamu malı). Beklenen satırlar "
          "beceri koşusundan önce elle, kütleler azalan açıklık sırasında toplanarak hesaplandı; yalnız aritmetik "
          "denetimi için ayrı bir `fractions.Fraction` hesabıyla karşılaştırıldı (beceri kodu değil). Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: her numunede satırlar açıklığa göre sayısal azalan dizildi, M kütlelerin toplamı alındı;
kümülatif kütle yukarıdan aşağı toplanarak C = kümülatif / M × 100, geçen = 100 − C, kalan = m / M × 100,
FM = Σ C(fm_sieves) / 100 bulundu. Her değer kesin değerinden bir kez `half_up` yuvarlandı. Çıkış sütunları
(numune), açıklık, kütle, retained_pct, cumulative_retained_pct, passing_pct, fineness_modulus.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da vektörle sınanamıyor):
- Toplam kütle M'nin 32 tam basamağı aşması (ör. iki tane 32 basamaklı kütle) için sözleşmede kural yok; bu
  noktayı sınayan vektör yazılmadı. `integer-digits-max` vektöründe M tam 32 basamaktır.
- Kütle `-0`: ondalık desen kuralı `-0`'ı sıfır sayar, kütle ≥ 0 koşulu sağlanır; geçerli kabul edildi ve
  aynen kopyalanır.
- `percent_decimals` ya da `fm_decimals` için JSON `1.0`/`2.0` geçersiz vektörü yazılmadı: vectors.json JCS ile
  yazıldığından `2.0` `2` olur ve girdi geçerli hâle gelir. Bunun yerine metin `"1"` sınandı.
- Geçersiz vektörlerde yalnız tek bir kural çiğnenir; diğer alanlar geçerlidir.

## single-specimen
Sözleşme Örnek 1. M = 0 + 20 + 80 + 100 + 120 + 100 + 60 + 20 = 500. Azalan sıra 9.5, 4.75, 2.36, 1.18, 0.6,
0.3, 0.15, 0 (tava). Kümülatif kütle 0, 20, 100, 200, 320, 420, 480, 500 → C 0, 4, 20, 40, 64, 84, 96, 100;
geçen 100, 96, 80, 60, 36, 16, 4, 0; kalan 0, 4, 16, 20, 24, 20, 12, 4 (1 basamak: `x.0`).
FM = (0 + 4 + 20 + 40 + 64 + 84 + 96) / 100 = 3.08 → `3.08`.

## multi-specimen
Sözleşme Örnek 2. S1 (tavasız): M = 50.5 + 99.3 + 40.2 + 10 = 200. 9.5: kalan 25.25 → `25.3` (tam yarı),
C 25.25 → `25.3`, geçen 74.75 → `74.8`. 4.75: kalan 49.65 → `49.7`, C 149.8 / 200 = 74.9, geçen 25.1.
2.36: kalan 20.1, C 190 / 200 = 95 → `95.0`, geçen `5.0`. 1.18: kalan 5, C 100, geçen 0 (en ince elek, tava
yok). FM = (25.25 + 74.9 + 95 + 100) / 100 = 2.9515 → `2.95`.
S2 (tavalı): M = 0 + 0 + 7 + 10 + 3 = 20. Sıra `9.50`, 4.75, 2.36, 1.18, 0. C 0, 0, 35, 85, 100; geçen 100,
100, 65, 15, 0; kalan 0, 0, 35, 50, 15. FM = (0 + 0 + 35 + 85) / 100 = 1.2 → `1.20` (`9.50` ile FM `9.5`
eşleşir). `not` sütunu düşer. S1 önce (ilk görülen).

## no-rows
Satırsız tablo, numune sütunlu: columns numune, elek, kalan + dört sabit ad, rows [].
Satırsız, numunesiz, tabloda adı geçmeyen `retained_pct` sütunu var: columns elek, kalan, retained_pct,
cumulative_retained_pct, passing_pct, fineness_modulus (girdideki `retained_pct` taşınmaz; sabit ad yazılır).
Satırsızken `fm_sieves` [], ["0"], ["4.75", "4.750"], [4.75]; `percent_decimals` 9; `mass_column` adı
`passing_pct` → INVALID_INPUT.

## decimals-range
Tek numune, satırlar 1.18/3, 0/0, 4.75/1, 2.36/2; FM elekleri 4.75, 2.36, 1.18. M = 6.
Azalan: 4.75 (1), 2.36 (2), 1.18 (3), tava (0). Kesin: kalan 100/6 = 16.666…, 33.333…, 50, 0;
C 16.666…, 50, 100, 100; geçen 83.333…, 50, 0, 0. FM = (16.666… + 50 + 100) / 100 = 1.666…
Basamak 0/0: kalan 17, 33, 50, 0; C 17, 50, 100, 100; geçen 83, 50, 0, 0; FM 2 (noktasız).
Basamak 8/8: 16.66666666|66… → 16.66666667; 33.33333333|33… → 33.33333333; 83.33333333|33… → 83.33333333;
50.00000000, 100.00000000, 0.00000000; FM 1.66666666|66… → 1.66666667.
`percent_decimals` -1, `fm_decimals` 9, `fm_decimals` "1" (metin) → INVALID_INPUT.

## pan-row
Satırlar -0/10, 0.00000001/30, 1/60; FM 1 ve 0.00000001; basamak 1/1. `-0` tava, en sona; 0.00000001 elek.
M = 100. Sıra 1, 0.00000001, -0. Kalan 60, 30, 10; C 60, 90, 100; geçen 40, 10, 0. FM = (60 + 90) / 100 = 1.5.
Tava hücresi `-0` aynen yazılır. Geçersiz: `0` ve `0.0` iki tava; açıklık `-0.00000001`; açıklık `pan`.

## total-mass-positive
Satırlar 2/0, 1/0.00000001, 0/-0; FM 2 ve 1; basamak 1/1. M = 0.00000001 > 0.
Kalan 0, 100, 0; C 0, 100, 100; geçen 100, 0, 0. FM = (0 + 100) / 100 = 1 → `1.0`.
Geçersiz: ikinci numunenin kütleleri `0`, `0.0`, `-0` (M = 0); kütle `-0.00000001`; kütle ` 20`.

## integer-digits-max
N = 32 dokuz, N8 = 31 dokuz ve 8 (N − 1). Satırlar 1/N8, N/1; FM N ve 1; basamak 8/8. M = N8 + 1 = N
(32 basamak). Sıra N, 1.
N: kalan = C = 100 / N ≈ 1.0 × 10^-30 → `0.00000000`; geçen = 100 − 100/N → 99.99999999|99… → `100.00000000`.
1: kalan = 100 (N − 1) / N = 100 − 100/N → `100.00000000`; C = 100; geçen 0.
FM = (100/N + 100) / 100 = 1 + 1/N → `1.00000000`.
Geçersiz: 33 basamaklı kütle (1 ve 32 sıfır).

## fraction-digits-max
8 kesir basamaklı değerler `pan-row` (açıklık ve FM eleği 0.00000001) ve `total-mass-positive` (kütle
0.00000001) vektörlerinde. Kütle `0.000000001` (9 basamak) → INVALID_INPUT.

## fm-sieves-presence
Satırlar 0.075/5, 10/10, 2.36/25, 9.5/20, 4.75/40; FM 2.36, 9.5, 4.75 (sırasız; 10 ve 0.075 FM'de yok);
basamak 2/3. M = 100. Sıra 10, 9.5, 4.75, 2.36, 0.075. Kalan 10, 20, 40, 25, 5; C 10, 30, 70, 95, 100;
geçen 90, 70, 30, 5, 0 (tavasız, en ince elekte 0). FM = (30 + 70 + 95) / 100 = 1.95 → `1.950`.
Geçersiz: FM 0.15 S2'de yok (S1: 0.3/5, 0.15/5; S2: 0.3/5, 0/5); S2 yalnız tava (FM 1 yok).

## row-order
`fm-sieves-presence` vektörü: 10, 9.5, 4.75, 2.36, 0.075 sayısal azalan; metin sırası (`9.5` > `4.75` >
`2.36` > `10` > `0.075`) ya da girdi sırası değil.

## half-up-tie
Satırlar 0.6/4, 2.36/1, 1.18/3; FM 2.36, 1.18, 0.6; basamak 0/2. M = 8. Sıra 2.36, 1.18, 0.6.
Kalan 12.5 → `13`, 37.5 → `38`, 50; C 12.5 → `13`, 50, 100; geçen 87.5 → `88`, 50, 0.
FM = (12.5 + 50 + 100) / 100 = 1.625 → `1.63` (half_even 1.62 verirdi; 12.5 → 12 verirdi).
Bağımsız yuvarlama: 2.36 satırında 13 + 88 = 101; kalanların toplamı 13 + 38 + 50 = 101. Geçen yuvarlanmış
C'den hesaplansaydı 87 olurdu.

## fm-from-exact
Sütun sırası kalan, x, elek; numune yok; basamak 0/2. Satırlar (kalan/elek) 0/2.36, 2/4.75, 498/0.3,
0/1.18, 0/0.6; FM 4.75, 2.36, 1.18, 0.6, 0.3. M = 500. Sıra 4.75, 2.36, 1.18, 0.6, 0.3.
C 0.4, 0.4, 0.4, 0.4, 100 → `0` ×4, `100`; geçen 99.6 → `100` ×4, 0; kalan 0.4 → `0`, 0, 0, 0, 99.6 → `100`.
FM = (4 × 0.4 + 100) / 100 = 1.016 → `1.02`; yuvarlanmış C'lerden (0 + 0 + 0 + 0 + 100) / 100 = 1.00 olurdu.
Çıkış sütunları elek, kalan, … (girdi sırası değil); `x` düşer.

## equal-decimal-forms
Satırlar 02.360/030, 00/010, 04.75/060; FM 4.750 ve 2.36; basamak 0/1. M = 30 + 10 + 60 = 100.
Sıra 04.75 (4.75), 02.360 (2.36), 00 (tava). Kalan 60, 30, 10; C 60, 90, 100; geçen 40, 10, 0.
FM = (60 + 90) / 100 = 1.5. Hücreler aynen. Geçersiz: aynı numunede `9.5` ve `9.50`.

## specimen-identity
Sütunlar id, elek, kalan; FM 2; basamak 0/2. İlk görülme sırası s1, 1, " ", S1, 1.0.
s1: 2/3, 0/1 → M 4: kalan 75, 25; C 75, 100; geçen 25, 0; FM 0.75.
1: 2/1 → M 1: kalan 100, C 100, geçen 0, FM 1.00. 1.0: 2/3 → aynı yüzdeler, FM 1.00.
" ": 2/1, 0/1 → 50, 50; C 50, 100; geçen 50, 0; FM 0.50. S1: 2/5, 0/5 → " " ile aynı.
`s1`/`S1` birleşseydi ya da `1`/`1.0` sayısal eşlenseydi (aynı numunede iki 2 açıklığı) sonuç farklı olurdu.
Geçersiz: numune hücresi `""`; `specimen_column` `null`.

## fixed-name-collision
Sütunlar Passing_pct (açıklık), " " (kütle), retained_pct (adı geçmiyor). Satırlar 1/3, 0/1; FM 1; basamak
1/2. M = 4. Kalan 75, 25; C 75, 100; geçen 25, 0; FM 0.75. Çıkış sütunları Passing_pct, " ", retained_pct,
cumulative_retained_pct, passing_pct, fineness_modulus; girdideki retained_pct hücreleri (`zz`, boş) taşınmaz.
Geçersiz: `mass_column` adı `passing_pct`; `sieve_column` ile `mass_column` aynı ad.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
SABIT = ["retained_pct", "cumulative_retained_pct", "passing_pct", "fineness_modulus"]
EK = ["elek", "kalan"]
NEK = ["numune", "elek", "kalan"]


def SA(tablo, fm, yuzde, fmb, sieve="elek", mass="kalan", **ek):
    girdi = {"table": tablo, "sieve_column": sieve, "mass_column": mass, "fm_sieves": fm,
             "percent_decimals": yuzde, "fm_decimals": fmb}
    girdi.update(ek)
    return girdi


N = "9" * 32
N8 = "9" * 31 + "8"
ORNEK1 = [["1.18", "100"], ["9.5", "0"], ["4.75", "20"], ["0", "20"], ["2.36", "80"], ["0.6", "120"],
          ["0.3", "100"], ["0.15", "60"]]
FM1 = ["9.5", "4.75", "2.36", "1.18", "0.6", "0.3", "0.15"]
ORNEK2 = [["S1", "4.75", "99.3", ""], ["S2", "2.36", "7", "x"], ["S1", "1.18", "10", ""], ["S2", "0", "3", ""],
          ["S1", "9.5", "50.5", ""], ["S2", "9.50", "0", ""], ["S2", "1.18", "10", ""], ["S1", "2.36", "40.2", ""],
          ["S2", "4.75", "0", ""]]
FM2 = ["1.18", "2.36", "4.75", "9.5"]
ONDALIK_T = [["1.18", "3"], ["0", "0"], ["4.75", "1"], ["2.36", "2"]]
ONDALIK_FM = ["4.75", "2.36", "1.18"]
GECERLI_IKI = T(NEK, [["S1", "1", "5"], ["S1", "0", "5"], ["S2", "1", "5"]])

VEKTORLER = [
    {"id": "single-specimen", "case": "typical", "covers": ["pan-row", "row-order", "single-specimen"],
     "oracle": "single-specimen",
     "input": SA(T(EK, ORNEK1), FM1, 1, 2),
     "expected": SONUC(EK + SABIT, [
         ["9.5", "0", "0.0", "0.0", "100.0", "3.08"], ["4.75", "20", "4.0", "4.0", "96.0", "3.08"],
         ["2.36", "80", "16.0", "20.0", "80.0", "3.08"], ["1.18", "100", "20.0", "40.0", "60.0", "3.08"],
         ["0.6", "120", "24.0", "64.0", "36.0", "3.08"], ["0.3", "100", "20.0", "84.0", "16.0", "3.08"],
         ["0.15", "60", "12.0", "96.0", "4.0", "3.08"], ["0", "20", "4.0", "100.0", "0.0", "3.08"]])},
    {"id": "multi-specimen", "case": "typical",
     "covers": ["equal-decimal-forms", "half-up-tie", "independent-rounding", "multi-specimen", "row-order"],
     "oracle": "multi-specimen",
     "input": SA(T(["numune", "elek", "kalan", "not"], ORNEK2), FM2, 1, 2, specimen_column="numune"),
     "expected": SONUC(NEK + SABIT, [
         ["S1", "9.5", "50.5", "25.3", "25.3", "74.8", "2.95"], ["S1", "4.75", "99.3", "49.7", "74.9", "25.1", "2.95"],
         ["S1", "2.36", "40.2", "20.1", "95.0", "5.0", "2.95"], ["S1", "1.18", "10", "5.0", "100.0", "0.0", "2.95"],
         ["S2", "9.50", "0", "0.0", "0.0", "100.0", "1.20"], ["S2", "4.75", "0", "0.0", "0.0", "100.0", "1.20"],
         ["S2", "2.36", "7", "35.0", "35.0", "65.0", "1.20"], ["S2", "1.18", "10", "50.0", "85.0", "15.0", "1.20"],
         ["S2", "0", "3", "15.0", "100.0", "0.0", "1.20"]])},
    # satırsız tablo
    {"id": "no-rows-specimen", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": SA(T(["numune", "elek", "kalan", "not"], []), FM2, 1, 2, specimen_column="numune"),
     "expected": SONUC(NEK + SABIT, [])},
    {"id": "no-rows-fixed-name-in-table", "case": "boundary", "covers": ["fixed-name-collision", "no-rows"],
     "oracle": "no-rows",
     "input": SA(T(["elek", "kalan", "retained_pct"], []), ["4.75"], 0, 0),
     "expected": SONUC(EK + SABIT, [])},
    {"id": "no-rows-empty-fm", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": SA(T(EK, []), [], 1, 2)},
    {"id": "no-rows-pan-fm", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": SA(T(EK, []), ["0"], 1, 2)},
    {"id": "no-rows-duplicate-fm", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": SA(T(EK, []), ["4.75", "4.750"], 1, 2)},
    {"id": "no-rows-numeric-fm", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": SA(T(EK, []), [4.75], 1, 2)},
    {"id": "no-rows-percent-decimals-nine", "case": "invalid", "covers": ["decimals-range", "no-rows"],
     "oracle": "sozlesme", "input": SA(T(EK, []), ["4.75"], 9, 2)},
    {"id": "no-rows-mass-fixed-name", "case": "invalid", "covers": ["fixed-name-collision", "no-rows"],
     "oracle": "sozlesme", "input": SA(T(["elek", "passing_pct"], []), ["4.75"], 1, 2, mass="passing_pct")},
    # kesir basamakları
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": SA(T(EK, ONDALIK_T), ONDALIK_FM, 0, 0),
     "expected": SONUC(EK + SABIT, [
         ["4.75", "1", "17", "17", "83", "2"], ["2.36", "2", "33", "50", "50", "2"],
         ["1.18", "3", "50", "100", "0", "2"], ["0", "0", "0", "100", "0", "2"]])},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": SA(T(EK, ONDALIK_T), ONDALIK_FM, 8, 8),
     "expected": SONUC(EK + SABIT, [
         ["4.75", "1", "16.66666667", "16.66666667", "83.33333333", "1.66666667"],
         ["2.36", "2", "33.33333333", "50.00000000", "50.00000000", "1.66666667"],
         ["1.18", "3", "50.00000000", "100.00000000", "0.00000000", "1.66666667"],
         ["0", "0", "0.00000000", "100.00000000", "0.00000000", "1.66666667"]])},
    {"id": "percent-decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": SA(T(EK, ONDALIK_T), ONDALIK_FM, -1, 2)},
    {"id": "fm-decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": SA(T(EK, ONDALIK_T), ONDALIK_FM, 2, 9)},
    {"id": "fm-decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": SA(T(EK, ONDALIK_T), ONDALIK_FM, 2, "1")},
    # tava
    {"id": "pan-negative-zero", "case": "boundary", "covers": ["fraction-digits-max", "pan-row"],
     "oracle": "pan-row",
     "input": SA(T(EK, [["-0", "10"], ["0.00000001", "30"], ["1", "60"]]), ["1", "0.00000001"], 1, 1),
     "expected": SONUC(EK + SABIT, [
         ["1", "60", "60.0", "60.0", "40.0", "1.5"], ["0.00000001", "30", "30.0", "90.0", "10.0", "1.5"],
         ["-0", "10", "10.0", "100.0", "0.0", "1.5"]])},
    {"id": "two-pans", "case": "invalid", "covers": ["pan-row"], "oracle": "sozlesme",
     "input": SA(T(EK, [["1", "5"], ["0", "1"], ["0.0", "1"]]), ["1"], 1, 2)},
    {"id": "negative-sieve", "case": "invalid", "covers": ["pan-row"], "oracle": "sozlesme",
     "input": SA(T(EK, [["1", "5"], ["-0.00000001", "1"]]), ["1"], 1, 2)},
    {"id": "sieve-word-pan", "case": "invalid", "covers": ["pan-row"], "oracle": "sozlesme",
     "input": SA(T(EK, [["1", "5"], ["pan", "1"]]), ["1"], 1, 2)},
    # toplam kütle
    {"id": "total-mass-tiny", "case": "boundary", "covers": ["fraction-digits-max", "total-mass-positive"],
     "oracle": "total-mass-positive",
     "input": SA(T(EK, [["2", "0"], ["1", "0.00000001"], ["0", "-0"]]), ["2", "1"], 1, 1),
     "expected": SONUC(EK + SABIT, [
         ["2", "0", "0.0", "0.0", "100.0", "1.0"], ["1", "0.00000001", "100.0", "100.0", "0.0", "1.0"],
         ["0", "-0", "0.0", "100.0", "0.0", "1.0"]])},
    {"id": "total-mass-zero", "case": "invalid", "covers": ["total-mass-positive"], "oracle": "sozlesme",
     "input": SA(T(NEK, [["S1", "1", "5"], ["S2", "1", "0"], ["S2", "0.5", "0.0"], ["S2", "0", "-0"]]), ["1"], 1, 2,
                 specimen_column="numune")},
    {"id": "negative-mass", "case": "invalid", "covers": ["total-mass-positive"], "oracle": "sozlesme",
     "input": SA(T(EK, [["1", "5"], ["0", "-0.00000001"]]), ["1"], 1, 2)},
    {"id": "mass-leading-space", "case": "invalid", "covers": ["total-mass-positive"], "oracle": "sozlesme",
     "input": SA(T(EK, [["1", " 20"], ["0", "5"]]), ["1"], 1, 2)},
    # basamak sınırları
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": SA(T(EK, [["1", N8], [N, "1"]]), [N, "1"], 8, 8),
     "expected": SONUC(EK + SABIT, [
         [N, "1", "0.00000000", "0.00000000", "100.00000000", "1.00000000"],
         ["1", N8, "100.00000000", "100.00000000", "0.00000000", "1.00000000"]])},
    {"id": "integer-digits-over-mass", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": SA(T(EK, [["1", "1" + "0" * 32], ["0", "5"]]), ["1"], 1, 2)},
    {"id": "fraction-digits-over-mass", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": SA(T(EK, [["1", "0.000000001"], ["0", "5"]]), ["1"], 1, 2)},
    # FM elekleri
    {"id": "fm-subset-unordered", "case": "boundary", "covers": ["fm-sieves-presence", "row-order"],
     "oracle": "fm-sieves-presence",
     "input": SA(T(EK, [["0.075", "5"], ["10", "10"], ["2.36", "25"], ["9.5", "20"], ["4.75", "40"]]),
                 ["2.36", "9.5", "4.75"], 2, 3),
     "expected": SONUC(EK + SABIT, [
         ["10", "10", "10.00", "10.00", "90.00", "1.950"], ["9.5", "20", "20.00", "30.00", "70.00", "1.950"],
         ["4.75", "40", "40.00", "70.00", "30.00", "1.950"], ["2.36", "25", "25.00", "95.00", "5.00", "1.950"],
         ["0.075", "5", "5.00", "100.00", "0.00", "1.950"]])},
    {"id": "fm-sieve-missing", "case": "invalid", "covers": ["fm-sieves-presence"], "oracle": "sozlesme",
     "input": SA(T(NEK, [["S1", "0.3", "5"], ["S1", "0.15", "5"], ["S2", "0.3", "5"], ["S2", "0", "5"]]),
                 ["0.3", "0.15"], 1, 2, specimen_column="numune")},
    {"id": "pan-only-specimen", "case": "invalid", "covers": ["fm-sieves-presence"], "oracle": "sozlesme",
     "input": SA(T(NEK, [["S1", "1", "5"], ["S2", "0", "5"]]), ["1"], 1, 2, specimen_column="numune")},
    # uçlar
    {"id": "half-up-tie-integer", "case": "edge", "covers": ["half-up-tie", "independent-rounding"],
     "oracle": "half-up-tie",
     "input": SA(T(EK, [["0.6", "4"], ["2.36", "1"], ["1.18", "3"]]), ["2.36", "1.18", "0.6"], 0, 2),
     "expected": SONUC(EK + SABIT, [
         ["2.36", "1", "13", "13", "88", "1.63"], ["1.18", "3", "38", "50", "50", "1.63"],
         ["0.6", "4", "50", "100", "0", "1.63"]])},
    {"id": "fm-from-exact", "case": "edge", "covers": ["column-order", "fm-from-exact", "independent-rounding"],
     "oracle": "fm-from-exact",
     "input": SA(T(["kalan", "x", "elek"], [["0", "", "2.36"], ["2", "a", "4.75"], ["498", "b", "0.3"],
                                           ["0", "c", "1.18"], ["0", "d", "0.6"]]),
                 ["4.75", "2.36", "1.18", "0.6", "0.3"], 0, 2),
     "expected": SONUC(EK + SABIT, [
         ["4.75", "2", "0", "0", "100", "1.02"], ["2.36", "0", "0", "0", "100", "1.02"],
         ["1.18", "0", "0", "0", "100", "1.02"], ["0.6", "0", "0", "0", "100", "1.02"],
         ["0.3", "498", "100", "100", "0", "1.02"]])},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms", "pan-row"],
     "oracle": "equal-decimal-forms",
     "input": SA(T(EK, [["02.360", "030"], ["00", "010"], ["04.75", "060"]]), ["4.750", "2.36"], 0, 1),
     "expected": SONUC(EK + SABIT, [
         ["04.75", "060", "60", "60", "40", "1.5"], ["02.360", "030", "30", "90", "10", "1.5"],
         ["00", "010", "10", "100", "0", "1.5"]])},
    {"id": "duplicate-sieve", "case": "invalid", "covers": ["equal-decimal-forms"], "oracle": "sozlesme",
     "input": SA(T(EK, [["9.5", "5"], ["9.50", "5"], ["0", "1"]]), ["9.5"], 1, 2)},
    {"id": "specimen-identity", "case": "edge", "covers": ["specimen-identity"], "oracle": "specimen-identity",
     "input": SA(T(["id", "elek", "kalan"], [["s1", "2", "3"], ["1", "2", "1"], [" ", "0", "1"], ["S1", "0", "5"],
                                            ["s1", "0", "1"], [" ", "2", "1"], ["S1", "2", "5"], ["1.0", "2", "3"]]),
                 ["2"], 0, 2, specimen_column="id"),
     "expected": SONUC(["id", "elek", "kalan"] + SABIT, [
         ["s1", "2", "3", "75", "75", "25", "0.75"], ["s1", "0", "1", "25", "100", "0", "0.75"],
         ["1", "2", "1", "100", "100", "0", "1.00"],
         [" ", "2", "1", "50", "50", "50", "0.50"], [" ", "0", "1", "50", "100", "0", "0.50"],
         ["S1", "2", "5", "50", "50", "50", "0.50"], ["S1", "0", "5", "50", "100", "0", "0.50"],
         ["1.0", "2", "3", "100", "100", "0", "1.00"]])},
    {"id": "specimen-empty", "case": "invalid", "covers": ["specimen-identity"], "oracle": "sozlesme",
     "input": SA(T(NEK, [["S1", "1", "5"], ["", "1", "5"]]), ["1"], 1, 2, specimen_column="numune")},
    {"id": "specimen-column-null", "case": "invalid", "covers": ["specimen-identity"], "oracle": "sozlesme",
     "input": SA(GECERLI_IKI, ["1"], 1, 2, specimen_column=None)},
    {"id": "fixed-name-case", "case": "edge", "covers": ["fixed-name-collision"], "oracle": "fixed-name-collision",
     "input": SA(T(["Passing_pct", " ", "retained_pct"], [["1", "3", "zz"], ["0", "1", ""]]), ["1"], 1, 2,
                 sieve="Passing_pct", mass=" "),
     "expected": SONUC(["Passing_pct", " "] + SABIT, [
         ["1", "3", "75.0", "75.0", "25.0", "0.75"], ["0", "1", "25.0", "100.0", "0.0", "0.75"]])},
    {"id": "mass-column-fixed-name", "case": "invalid", "covers": ["fixed-name-collision"], "oracle": "sozlesme",
     "input": SA(T(["elek", "passing_pct"], [["1", "5"], ["0", "1"]]), ["1"], 1, 2, mass="passing_pct")},
    {"id": "same-sieve-mass-column", "case": "invalid", "oracle": "sozlesme",
     "input": SA(T(EK, [["1", "5"]]), ["1"], 1, 2, mass="elek")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": SA(T(EK, ORNEK1), FM1, 1, 2, total_mass="500")},
]
