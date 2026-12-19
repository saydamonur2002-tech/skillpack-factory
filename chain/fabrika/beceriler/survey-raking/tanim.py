from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "survey-raking"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Rake survey weights to given marginal target shares by iterative proportional fitting for a fixed "
            "number of rounds, exactly with 8-digit half-up steps, and append the final weight as a new column. "
            "Use it for survey weighting.")
GOVDE = (
    "Satırları katılımcı olan ortak tabloda örneklem ağırlıklarını, verilen marjinal hedef oranlara yinelemeli "
    "oransal uydurmayla (raking) sabit tur sayısı kadar ayarlar ve son ağırlığı `output_column` adıyla tablonun "
    "sonuna ekler. Kaynak: Deming, W. E. ve Stephan, F. F. (1940), Annals of Mathematical Statistics 11 (atıf "
    "bellekten, doğrulanmadı).\n\n"
    "Girdi: `table`, `weight_column` (isteğe bağlı; yoksa her başlangıç ağırlığı 1), `margins` (en az 1 öğe; her "
    "öğe tam olarak `column` ve `targets`), `iterations` (1–100 JSON tam sayısı), `decimals` (0–8 JSON tam "
    "sayısı), `output_column`; başka alan yoktur.\n\n"
    "- Başlangıç ağırlığı hücresi ondalık metin ve > 0. Her marjin sütunu tabloda vardır, `weight_column` "
    "değildir ve listede bir kez geçer; liste sırası uygulama sırasıdır.\n"
    "- `targets` en az 1 anahtar; anahtar boş dizgi olamaz; her hedef ondalık metin ve > 0; bir marjindeki "
    "hedeflerin kesin toplamı tam olarak 1.\n"
    "- Kategori eşleşmesi birebir dizgi eşitliğidir: harf duyarlı, kırpma yok; yalnız boşluktan oluşan değer ayrı "
    "bir kategoridir; boş hücre geçersizdir. Veride bulunup hedefi olmayan ve hedefi olup veride bulunmayan "
    "kategori geçersizdir; bu yüzden satırsız tablo her zaman geçersizdir.\n"
    "- T0 = başlangıç ağırlıklarının kesin toplamı; hedef toplamı her adımda T0'dır. Bir tur, marjinlerin sırayla "
    "birer kez uygulanmasıdır. Bir marjinde her kategori k için W_k o andaki ağırlıkların kesin toplamıdır; her "
    "ağırlık w yerine w·hedef_k·T0/W_k yazılır, bütün kategoriler marjin öncesi ağırlıklardan hesaplanır.\n"
    "- Her marjin adımından sonra her ağırlık 8 kesir basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır; "
    "sonraki toplamlar bu değerlerden kesin hesaplanır; sapma düzeltilmez. Bir ağırlık 8 basamakta 0'a "
    "yuvarlanırsa girdi geçersizdir.\n"
    "- Tam olarak `iterations` tur dönülür; erken durma ve yakınsama garantisi yoktur.\n"
    "- Yazım: son 8 basamaklı ağırlık `decimals` basamağına `half_up` yuvarlanır ve tam `decimals` basamakla "
    "yazılır (`decimals` 0 ise nokta yok). Sonuç 32 tam basamağı aşarsa girdi geçersizdir.\n"
    "- Sütun sırası: girdi sütunları aynen, sonra `output_column` (boş değil, tabloda yok). Satır sırası ve diğer "
    "hücreler değişmez. Adı geçmeyen sütunlar denetlenmez.\n\n"
    "Önkoşullar: ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç). Sütun adları harf duyarlı "
    "birebir eşleşir. Her satır başlık genişliğindedir. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT "
    "yapar. Kayan nokta yoktur.\n\n"
    "Kapsam dışı: ağırlık kırpma, tasarım etkisi ve hedeflerin veri kaynağı. Sonuç bilimsel ya da resmî bir sonuç, "
    "karar veya tavsiye değildir; yalnız tanımlanan hesaptır.")
_ONDALIK = {"type": "string", "pattern": ONDALIK}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "margins", "iterations", "decimals", "output_column"],
    "description": "Katılımcı tablosu, isteğe bağlı başlangıç ağırlığı sütunu, sıralı marjin hedefleri, tur sayısı, "
                   "kesir basamağı ve yeni ağırlık sütununun adı.",
    "properties": {
        "table": TABLO, "weight_column": SUTUN_ADI,
        "margins": {"type": "array", "minItems": 1, "items": {
            "type": "object", "additionalProperties": False, "required": ["column", "targets"],
            "properties": {"column": SUTUN_ADI,
                           "targets": {"type": "object", "minProperties": 1, "additionalProperties": _ONDALIK}}}},
        "iterations": {"type": "integer", "minimum": 1, "maximum": 100},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
        "output_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["initial-weights", "single-margin", "two-margins"]
SINIRLAR = ["category-coverage", "decimals-range", "initial-weight-positive", "integer-digits-max",
            "iterations-range", "no-rows", "target-positive", "target-sum-exact", "weight-rounds-to-zero"]
UCLAR = ["decimal-forms", "exact-categories", "half-up-output", "internal-rounding", "margin-order",
         "no-convergence", "sum-drift"]
KAPSAM = {
    "two-margins": "İki marjin (sözleşme Örnek 1 ve 2): tek turda iki marjin birden uyar; iki turda iç yuvarlama.",
    "single-margin": "Tek marjin: üç kategori, ağırlıksız 7 satır; sözleşme Örnek 3'te ikinci tur değiştirmez.",
    "initial-weights": "Başlangıç ağırlık sütunu (sözleşme Örnek 3): T0 ağırlık toplamıdır, satır sayısı değil.",
    "iterations-range": "`iterations` 1 ve 100 geçerli (uyan ağırlıklar 100 turda değişmez); 0 ve 101 INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 INVALID_INPUT.",
    "target-sum-exact": "`0.33` + `0.67` ve `0.33333333` + `0.33333333` + `0.33333334` geçerli; `0.3` + `0.6` ve "
                        "`0.3` + `0.70000001` INVALID_INPUT.",
    "target-positive": "Hedef `0.00000001` geçerli; `0` INVALID_INPUT.",
    "initial-weight-positive": "Başlangıç ağırlığı `0.00000001` geçerli; `0`, `-0` ve `-1` INVALID_INPUT.",
    "weight-rounds-to-zero": "Adım sonunda tam 0.000000005 yukarı yuvarlanır (geçerli); 0.0000000048 → 0 "
                             "INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı ağırlık geçerli; `half_up` yuvarlamayla 10^32 ve 33 basamaklı ağırlık "
                          "INVALID_INPUT.",
    "no-rows": "Satırsız tablo her zaman INVALID_INPUT (hedefi olan kategori veride yok).",
    "category-coverage": "Bütün kategoriler hem veride hem hedefte geçerli; veride olup hedefte olmayan ve hedefte "
                         "olup veride olmayan kategori INVALID_INPUT.",
    "internal-rounding": "Her marjin adımından sonra 8 basamağa `half_up`: 2/3 → 0.66666667, 7/6 → 1.16666667.",
    "no-convergence": "Son turdan sonra önceki marjin tam uymaz (sözleşme Örnek 2: K toplamı 2.99757199, 3 değil).",
    "sum-drift": "İç yuvarlama yüzünden toplam T0'dan sapar ve düzeltilmez (5.00000001, 2.00000001).",
    "margin-order": "Aynı marjinler ters sırada başka sonuç verir: [0.50, 1.50, 1.00] ve [0.50, 1.00, 1.50].",
    "half-up-output": "Yazımda tam yarı yukarı: 1.005 → `1.01`.",
    "exact-categories": "`Genc`, `genc` ve `\" \"` ayrı kategoriler; adı geçmeyen `kod` sütunundaki boş hücre "
                        "denetlenmez.",
    "decimal-forms": "`02.0`, `1.50` ağırlıklar ve `0.50`, `00.5` hedefler sayısal değeriyle; hücreler aynen kalır.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "target-sum-short"
OGRETI = ("Her marjin adımında bir kategorinin bütün ağırlıkları aynı çarpanla (hedef oranı × başlangıç toplamı / "
          "kategorinin o anki toplamı) çarpılır, ardından her ağırlık 8 basamağa `half_up` yuvarlanır. Marjinler "
          "liste sırasıyla uygulanır ve tam `iterations` tur dönülür; son uygulanan marjin uyar, öncekiler yaklaşık "
          "kalabilir. Hedefler kesin toplamı 1 olan pozitif oranlardır; her veri kategorisinin hedefi, her hedefin "
          "verisi olmalıdır.")
KAYNAK = ("Yöntem: Deming, W. E. ve Stephan, F. F. (1940), \"On a least squares adjustment of a sampled frequency "
          "table when the expected marginal totals are known\", Annals of Mathematical Statistics 11 (atıf "
          "bellekten, doğrulanmadı); yinelemeli oransal uydurma kendi sözlerimizle. Beklenen ağırlıklar beceri "
          "koşusundan önce elle, adım adım (çarpan, 8 basamağa `half_up`) hesaplandı; yalnız aritmetik denetimi "
          "için ayrı bir `fractions.Fraction` hesabıyla karşılaştırıldı (beceri kodu değil). Sözleşmenin üç elle "
          "hesaplanmış örneği aynen vektördür; Örnek 2'nin ara değerleri ayrıca yeniden hesaplandı. Ortak "
          "`fabrika/tablo.py` gömülü.")

N = "9" * 32

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her marjin adımında kategori k için çarpan = hedef_k·T0/W_k (kesin kesir), yeni ağırlık
w·çarpan, sonra 8 kesir basamağına `half_up`. Yazım `decimals` basamağına `half_up`. Yeni sütun en sonda.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor):
- Sonuç `{"table": {...}}` biçimindedir (sözleşme örnekleri).
- "Sonuç 32 tam basamağı aşarsa" `decimals` yuvarlamasından sonra yazılacak değere uygulandı (Yazım maddesinde
  geçer): 8 basamakta N.5 olan ağırlık `decimals` 0 ile 10^32 olur ve geçersizdir.
- Ara değerlerin (T0, W_k, 8 basamaklı ara ağırlıklar) 32 tam basamağı aşması sözleşmede ayrıca düzenlenmediği
  için bunu sınayan geçerli vektör yazılmadı. Geçersiz `integer-digits-over` vektöründe T0 33 basamaklıdır ama
  yazılacak ağırlık da 33 basamaklı olduğundan sonuç her yorumda INVALID_INPUT'tur.
- Yazımda 0'a yuvarlanan son ağırlığın (`decimals` küçükken) durumu sözleşmede ayrıca yazmaz (yalnız iç adımdaki
  0 geçersiz); bunu sınayan vektör yazılmadı.
- `iterations` ve `decimals` için JSON `2.0` değeri sözleşmeye göre geçersizdir; ama vectors.json JCS ile
  yazıldığından `2.0` `2` olarak yazılır ve girdi geçerli hâle gelir. Bu yüzden bu durum için vektör yazılmadı;
  yalnız burada not edildi.
- `N` = 32 dokuz.

## contract-example-1
Sözleşme Örnek 1 aynen. T0 4. bolge: K çarpan 0.3·4/2 = 3/5, G 0.7·4/2 = 7/5 → 0.6, 0.6, 1.4, 1.4. yas: genc
(KT-1 0.6, KT-3 1.4) W 2, çarpan 0.4·4/2 = 4/5 → 0.48, 1.12; yasli (KT-2 0.6, KT-4 1.4) W 2, çarpan 6/5 → 0.72,
1.68. decimals 2: `0.48`, `0.72`, `1.12`, `1.68`.

## iterations-hundred
Örnek 1 girdisi, `iterations` 100. Tur 1 sonunda K 1.2 = 0.3·4, G 2.8, genc 1.6, yasli 2.4; tur 2'den başlayarak
bütün çarpanlar 1, ağırlıklar değişmez → aynı çıktı.

## contract-example-2
Sözleşme Örnek 2 aynen ve ara değerler yeniden hesaplandı. T0 5; hedef·T0: K 3, G 2, genc 3.5, yasli 1.5.
Ağırlıklar KT-1, KT-2, KT-3, KT-4, KT-6:
1. Tur 1 bolge: W_K 2 → çarpan 3/2; W_G 3 → 2/3: 1.5, 1.5, 0.66666667 (0.66666666|67 yukarı) üç kez.
2. Tur 1 yas: W_genc = 1.5 + 1.33333334 = 2.83333334, W_yasli = 2.16666667 → 1.5·3.5/2.83333334 =
   1.85294117|6… → 1.85294117; 1.5·1.5/2.16666667 = 1.03846153|8… → 1.03846154; 0.66666667·3.5/2.83333334 =
   0.82352941|1… → 0.82352941 (iki kez); 0.66666667·1.5/2.16666667 = 0.46153846|… → 0.46153846.
3. Tur 2 bolge: W_K = 2.89140271, W_G = 2.10859728 → 1.92253521, 1.07746479, 0.78111588, 0.78111588, 0.43776824.
4. Tur 2 yas: W_genc = 3.48476697, W_yasli = 1.51523303 → 1.93093923, 1.06663276, 0.78453039, 0.78453039,
   0.43336724.
decimals 4: `1.9309`, `1.0666`, `0.7845`, `0.7845`, `0.4334`.

## decimals-eight
Örnek 2 girdisi, decimals 8: 8 basamaklı son değerler aynen: `1.93093923`, `1.06663276`, `0.78453039`,
`0.78453039`, `0.43336724`. Toplam 5.00000001 (sapma, düzeltilmez); K toplamı 1.93093923 + 1.06663276 =
2.99757199 ≠ 3 (yakınsama yok).

## contract-example-3
Sözleşme Örnek 3 aynen. T0 = 2 + 1 + 1 + 4 = 8; hedef·T0: A 3.2, B 4.8. Tur 1: W_A 3, çarpan 16/15 →
2.13333333 (32/15 = 2.13333333|3), 1.06666667 (16/15 = 1.06666666|67); W_B 5, çarpan 24/25 → 0.96, 3.84. Tur 2:
W_A = 3.2, W_B = 4.8 → çarpanlar 1. decimals 3: `2.133`, `1.067`, `0.960`, `3.840`.

## decimals-zero
Örnek 3 girdisi, decimals 0: 2.13333333 → `2`, 1.06666667 → `1`, 0.96 → `1`, 3.84 → `4`.

## three-categories
Ağırlıksız 7 satır, sıra A, B, C, A, B, C, A. T0 7. Hedef A 0.5, B 0.3, C 0.2. A: W 3, çarpan 3.5/3 = 7/6 →
1.16666666|67 → 1.16666667; B: W 2, çarpan 2.1/2 = 1.05; C: W 2, çarpan 1.4/2 = 0.7. decimals 4: A `1.1667`,
B `1.0500`, C `0.7000`.

## target-sum-thirds
Ağırlıksız A, B, B. T0 3. Hedef A 0.33, B 0.67 (toplam kesin 1). A: 0.33·3/1 = 0.99; B: 0.67·3/2 = 2.01/2 = 1.005.
decimals 2: `0.99`; 1.005 tam yarı → `1.01`.

## target-sum-eight-digits
Ağırlıksız A, B, C. T0 3. Hedefler 0.33333333, 0.33333333, 0.33333334 (toplam 1). A, B: 0.99999999; C: 1.00000002.
decimals 8.

## target-tiny
Ağırlıksız A, B. T0 2. Hedef A 0.00000001 → 0.00000002; B 0.99999999 → 1.99999998. decimals 8.

## weight-rounding-tie
w0: A 0.00000001, A 0.99999999, B 1. T0 = 2; W_A = 1. Hedef A 0.25 → çarpan 0.25·2/1 = 1/2: 0.000000005 tam yarı →
0.00000001 (0 değil, geçerli); 0.499999995 → 0.50000000. B: 0.75·2/1 = 1.5 → 1.5. decimals 8: `0.00000001`,
`0.50000000`, `1.50000000`; toplam 2.00000001 (sapma).
Geçersiz (weight-rounds-to-zero): hedef A 0.24, B 0.76 → çarpan 0.48 → 0.0000000048 → 8 basamakta 0 →
INVALID_INPUT.

## integer-digits-max
Tek satır, tek kategori: w0 `N.5`, hedef A `1`. T0 = N.5; çarpan 1·T0/T0 = 1 → N.50000000. decimals 1 → `N.5`
(32 tam basamak). Geçersiz (integer-digits-over-rounding): decimals 0 → N + 1 = 10^32 (33 basamak).
Geçersiz (integer-digits-over): w0 A N, B N; hedef A 0.99999999, B 0.00000001 → A = 0.99999999·2N =
1.99999998·N ≈ 2·10^32 (33 basamak).

## margin-order-first
Ağırlıksız KT-1 K genc, KT-2 K yasli, KT-3 G genc. T0 3; bütün hedefler 0.5 → hedef·T0 1.5. Sıra bolge, yas.
bolge: K W 2 → çarpan 0.75 → 0.75, 0.75; G W 1 → 1.5. yas: genc (KT-1 0.75 + KT-3 1.5 = 2.25) çarpan 2/3 →
0.5, 1; yasli (KT-2 0.75) çarpan 2 → 1.5. decimals 2: `0.50`, `1.50`, `1.00`.

## margin-order-second
Aynı veri, sıra yas, bolge. yas: genc W 2 → 0.75 (KT-1, KT-3); yasli W 1 → 1.5 (KT-2). bolge: K (0.75 + 1.5 =
2.25) çarpan 2/3 → KT-1 0.5, KT-2 1; G (0.75) çarpan 2 → KT-3 1.5. decimals 2: `0.50`, `1.00`, `1.50`.

## exact-categories
Ağırlıksız; yas değerleri `Genc`, `genc`, `" "`; hedefler Genc 0.2, genc 0.3, `" "` 0.5. T0 3; her kategori bir
satır → 0.6, 0.9, 1.5. decimals 1. `kod` sütununda boş hücre denetlenmez.

## decimal-forms
w0 `02.0` (A), `1.50` (A), `0.5` (B). T0 = 4; W_A = 3.5. Hedef A `0.50` → çarpan 0.5·4/3.5 = 4/7: 2·4/7 = 8/7 =
1.14285714|28… → 1.14285714; 1.5·4/7 = 6/7 = 0.85714285|71… → 0.85714286. Hedef B `00.5` → çarpan 2/0.5 = 4 →
2. decimals 3: `1.143`, `0.857`, `2.000`. Hücreler aynen kalır.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
M = lambda sutun, hedefler: {"column": sutun, "targets": hedefler}  # noqa: E731


def B(tablo, marjinler, tur, ondalik, agirlik=None, cikis="agirlik"):
    girdi = {"table": tablo}
    if agirlik is not None:
        girdi["weight_column"] = agirlik
    girdi.update({"margins": marjinler, "iterations": tur, "decimals": ondalik, "output_column": cikis})
    return girdi


EK = lambda sutunlar, satirlar, degerler: {  # noqa: E731
    "table": T(sutunlar + ["agirlik"], [s + [d] for s, d in zip(satirlar, degerler)])}
KBY = ["kod", "bolge", "yas"]
KGW = ["kod", "grup", "w0"]
KG = ["kod", "grup"]
ORNEK1 = [["KT-1", "K", "genc"], ["KT-2", "K", "yasli"], ["KT-3", "G", "genc"], ["KT-4", "G", "yasli"]]
M1 = [M("bolge", {"K": "0.3", "G": "0.7"}), M("yas", {"genc": "0.4", "yasli": "0.6"})]
ORNEK2 = [["KT-1", "K", "genc"], ["KT-2", "K", "yasli"], ["KT-3", "G", "genc"], ["KT-4", "G", "genc"],
          ["KT-6", "G", "yasli"]]
M2 = [M("bolge", {"K": "0.6", "G": "0.4"}), M("yas", {"genc": "0.7", "yasli": "0.3"})]
ORNEK3 = [["KT-1", "A", "2"], ["KT-2", "A", "1"], ["KT-3", "B", "1"], ["KT-4", "B", "4"]]
M3 = [M("grup", {"A": "0.4", "B": "0.6"})]
UC = [["KT-1", "A"], ["KT-2", "B"], ["KT-3", "C"], ["KT-4", "A"], ["KT-5", "B"], ["KT-6", "C"], ["KT-7", "A"]]
UC_M = [M("grup", {"A": "0.5", "B": "0.3", "C": "0.2"})]
ABB = [["KT-1", "A"], ["KT-2", "B"], ["KT-3", "B"]]
ABC = [["KT-1", "A"], ["KT-2", "B"], ["KT-3", "C"]]
AB = [["KT-1", "A"], ["KT-2", "B"]]
AB_M = lambda a, b: [M("grup", {"A": a, "B": b})]  # noqa: E731
TIE = [["KT-1", "A", "0.00000001"], ["KT-2", "A", "0.99999999"], ["KT-3", "B", "1"]]
SIRA = [["KT-1", "K", "genc"], ["KT-2", "K", "yasli"], ["KT-3", "G", "genc"]]
SIRA_B = M("bolge", {"K": "0.5", "G": "0.5"})
SIRA_Y = M("yas", {"genc": "0.5", "yasli": "0.5"})
HARF = [["", "Genc"], ["KT-2", "genc"], ["", " "]]
HARF_M = [M("yas", {"Genc": "0.2", "genc": "0.3", " ": "0.5"})]
BICIM = [["KT-1", "A", "02.0"], ["KT-2", "A", "1.50"], ["KT-3", "B", "0.5"]]
AGIRLIKLI = lambda *w: [[f"KT-{i + 1}", g, x] for i, (g, x) in enumerate(w)]  # noqa: E731

VEKTORLER = [
    {"id": "contract-example-1", "case": "typical", "covers": ["category-coverage", "iterations-range", "two-margins"],
     "oracle": "contract-example-1", "input": B(T(KBY, ORNEK1), M1, 1, 2),
     "expected": EK(KBY, ORNEK1, ["0.48", "0.72", "1.12", "1.68"])},
    {"id": "contract-example-2", "case": "typical",
     "covers": ["internal-rounding", "no-convergence", "sum-drift", "two-margins"],
     "oracle": "contract-example-2", "input": B(T(KBY, ORNEK2), M2, 2, 4),
     "expected": EK(KBY, ORNEK2, ["1.9309", "1.0666", "0.7845", "0.7845", "0.4334"])},
    {"id": "contract-example-3", "case": "typical", "covers": ["initial-weights", "single-margin"],
     "oracle": "contract-example-3", "input": B(T(KGW, ORNEK3), M3, 2, 3, agirlik="w0"),
     "expected": EK(KGW, ORNEK3, ["2.133", "1.067", "0.960", "3.840"])},
    {"id": "three-categories", "case": "typical", "covers": ["internal-rounding", "single-margin"],
     "oracle": "three-categories", "input": B(T(KG, UC), UC_M, 1, 4),
     "expected": EK(KG, UC, ["1.1667", "1.0500", "0.7000", "1.1667", "1.0500", "0.7000", "1.1667"])},
    # sınırlar
    {"id": "iterations-hundred", "case": "boundary", "covers": ["iterations-range"], "oracle": "iterations-hundred",
     "input": B(T(KBY, ORNEK1), M1, 100, 2), "expected": EK(KBY, ORNEK1, ["0.48", "0.72", "1.12", "1.68"])},
    {"id": "iterations-zero", "case": "invalid", "covers": ["iterations-range"], "oracle": "sozlesme",
     "input": B(T(KBY, ORNEK1), M1, 0, 2)},
    {"id": "iterations-over", "case": "invalid", "covers": ["iterations-range"], "oracle": "sozlesme",
     "input": B(T(KBY, ORNEK1), M1, 101, 2)},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-zero",
     "input": B(T(KGW, ORNEK3), M3, 2, 0, agirlik="w0"), "expected": EK(KGW, ORNEK3, ["2", "1", "1", "4"])},
    {"id": "decimals-eight", "case": "boundary",
     "covers": ["decimals-range", "internal-rounding", "no-convergence", "sum-drift"], "oracle": "decimals-eight",
     "input": B(T(KBY, ORNEK2), M2, 2, 8),
     "expected": EK(KBY, ORNEK2, ["1.93093923", "1.06663276", "0.78453039", "0.78453039", "0.43336724"])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(KBY, ORNEK1), M1, 1, 9)},
    {"id": "target-sum-thirds", "case": "boundary", "covers": ["half-up-output", "target-sum-exact"],
     "oracle": "target-sum-thirds", "input": B(T(KG, ABB), AB_M("0.33", "0.67"), 1, 2),
     "expected": EK(KG, ABB, ["0.99", "1.01", "1.01"])},
    {"id": "target-sum-eight-digits", "case": "boundary", "covers": ["target-sum-exact"],
     "oracle": "target-sum-eight-digits",
     "input": B(T(KG, ABC), [M("grup", {"A": "0.33333333", "B": "0.33333333", "C": "0.33333334"})], 1, 8),
     "expected": EK(KG, ABC, ["0.99999999", "0.99999999", "1.00000002"])},
    {"id": "target-sum-short", "case": "invalid", "covers": ["target-sum-exact"], "oracle": "sozlesme",
     "input": B(T(KG, AB), AB_M("0.3", "0.6"), 1, 2)},
    {"id": "target-sum-over", "case": "invalid", "covers": ["target-sum-exact"], "oracle": "sozlesme",
     "input": B(T(KG, AB), AB_M("0.3", "0.70000001"), 1, 2)},
    {"id": "target-tiny", "case": "boundary", "covers": ["target-positive"], "oracle": "target-tiny",
     "input": B(T(KG, AB), AB_M("0.00000001", "0.99999999"), 1, 8),
     "expected": EK(KG, AB, ["0.00000002", "1.99999998"])},
    {"id": "target-zero", "case": "invalid", "covers": ["target-positive"], "oracle": "sozlesme",
     "input": B(T(KG, AB), AB_M("0", "1"), 1, 2)},
    {"id": "weight-rounding-tie", "case": "boundary",
     "covers": ["initial-weight-positive", "initial-weights", "sum-drift", "weight-rounds-to-zero"],
     "oracle": "weight-rounding-tie", "input": B(T(KGW, TIE), AB_M("0.25", "0.75"), 1, 8, agirlik="w0"),
     "expected": EK(KGW, TIE, ["0.00000001", "0.50000000", "1.50000000"])},
    {"id": "weight-rounds-to-zero", "case": "invalid", "covers": ["weight-rounds-to-zero"], "oracle": "sozlesme",
     "input": B(T(KGW, TIE), AB_M("0.24", "0.76"), 1, 8, agirlik="w0")},
    {"id": "initial-weight-zero", "case": "invalid", "covers": ["initial-weight-positive"], "oracle": "sozlesme",
     "input": B(T(KGW, AGIRLIKLI(("A", "1"), ("B", "0"))), AB_M("0.5", "0.5"), 1, 2, agirlik="w0")},
    {"id": "initial-weight-negative-zero", "case": "invalid", "covers": ["initial-weight-positive"],
     "oracle": "sozlesme",
     "input": B(T(KGW, AGIRLIKLI(("A", "-0"), ("B", "1"))), AB_M("0.5", "0.5"), 1, 2, agirlik="w0")},
    {"id": "initial-weight-negative", "case": "invalid", "covers": ["initial-weight-positive"], "oracle": "sozlesme",
     "input": B(T(KGW, AGIRLIKLI(("A", "-1"), ("B", "1"), ("A", "3"))), AB_M("0.5", "0.5"), 1, 2, agirlik="w0")},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": B(T(KGW, [["KT-1", "A", N + ".5"]]), [M("grup", {"A": "1"})], 1, 1, agirlik="w0"),
     "expected": EK(KGW, [["KT-1", "A", N + ".5"]], [N + ".5"])},
    {"id": "integer-digits-over-rounding", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(KGW, [["KT-1", "A", N + ".5"]]), [M("grup", {"A": "1"})], 1, 0, agirlik="w0")},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(KGW, AGIRLIKLI(("A", N), ("B", N))), AB_M("0.99999999", "0.00000001"), 1, 2, agirlik="w0")},
    {"id": "no-rows", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(KG, []), [M("grup", {"A": "1"})], 1, 2)},
    {"id": "data-category-without-target", "case": "invalid", "covers": ["category-coverage"], "oracle": "sozlesme",
     "input": B(T(KG, ABC), AB_M("0.5", "0.5"), 1, 2)},
    {"id": "target-without-data", "case": "invalid", "covers": ["category-coverage"], "oracle": "sozlesme",
     "input": B(T(KG, AB), [M("grup", {"A": "0.4", "B": "0.4", "C": "0.2"})], 1, 2)},
    # uçlar
    {"id": "margin-order-first", "case": "edge", "covers": ["margin-order"], "oracle": "margin-order-first",
     "input": B(T(KBY, SIRA), [SIRA_B, SIRA_Y], 1, 2), "expected": EK(KBY, SIRA, ["0.50", "1.50", "1.00"])},
    {"id": "margin-order-second", "case": "edge", "covers": ["margin-order"], "oracle": "margin-order-second",
     "input": B(T(KBY, SIRA), [SIRA_Y, SIRA_B], 1, 2), "expected": EK(KBY, SIRA, ["0.50", "1.00", "1.50"])},
    {"id": "exact-categories", "case": "edge", "covers": ["category-coverage", "exact-categories"],
     "oracle": "exact-categories", "input": B(T(["kod", "yas"], HARF), HARF_M, 1, 1),
     "expected": EK(["kod", "yas"], HARF, ["0.6", "0.9", "1.5"])},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms", "internal-rounding"],
     "oracle": "decimal-forms", "input": B(T(KGW, BICIM), AB_M("0.50", "00.5"), 1, 3, agirlik="w0"),
     "expected": EK(KGW, BICIM, ["1.143", "0.857", "2.000"])},
    # önkoşullar ve şema
    {"id": "same-column-two-margins", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(KG, AB), AB_M("0.5", "0.5") + AB_M("0.4", "0.6"), 1, 2)},
    {"id": "margin-is-weight-column", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(KGW, AGIRLIKLI(("A", "1"), ("B", "2"))), [M("w0", {"1": "0.5", "2": "0.5"})], 1, 2, agirlik="w0")},
    {"id": "unknown-margin-column", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(KG, AB), [M("bolge", {"A": "0.5", "B": "0.5"})], 1, 2)},
    {"id": "output-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(KG, AB), AB_M("0.5", "0.5"), 1, 2, cikis="kod")},
    {"id": "margin-extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(KG, AB), [{"column": "grup", "targets": {"A": "0.5", "B": "0.5"}, "order": 1}], 1, 2)},
    {"id": "targets-empty", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(KG, AB), [M("grup", {})], 1, 2)},
    {"id": "empty-category-cell", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(KG, AB + [["KT-3", ""]]), AB_M("0.5", "0.5"), 1, 2)},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(T(KG, AB), AB_M("0.5", "0.5"), 1, 2), "trim": True}},
]
