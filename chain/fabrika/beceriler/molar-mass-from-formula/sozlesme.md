# molar-mass-from-formula 0.1.0 sözleşmesi

Görev: her satırda bir sütundaki kimyasal formül metnini çözümleyip gömülü atom ağırlığı tablosuyla mol kütlesini (g/mol) hesaplar ve tek yeni sütun olarak en sona ekler. Kaynak: mol kütlesi tanımı M = Σ (atom sayısı × standart atom ağırlığı) × M_u; molar kütle sabiti M_u bu sözleşmede tanım gereği 1 g/mol alınır (2019 SI'dan sonraki ölçülmüş değerden farkı yaklaşık 3.5 × 10⁻¹⁰ bağıldır ve yok sayılır); atom ağırlıkları IUPAC/CIAAW "Standard atomic weights of the elements 2021" (Prohaska ve ark., Pure Appl. Chem. 94 (2022) 573–600) kısaltılmış (abridged, en çok beş anlamlı basamak) değerleridir. Değerler ölçüm olgusudur; kamu malı karşılaştırma kaynağı: ABD NIST "Atomic Weights and Isotopic Compositions for All Elements" (Coursey, Schwab, Tsai, Dragoset; ABD hükümeti yayını), IUPAC standart atom ağırlıklarını aralık gösterimiyle verir. Kaynak tablo kopyalanmamıştır: aşağıdaki tablo bu sözleşmenin kendi düzenidir ve bağlayıcıdır. Kod alınmamıştır; yalnız tanım ve formül.

Girdi: `{"table": ortak tablo, "formula_column": ad, "output_column": ad, "decimals": 0–8 tam sayı}`; dört alanın hepsi zorunlu, başka alan yok.

Kapsam: yalnız formül metninden mol kütlesi. Yük (`+`, `-`, `^`), izotop gösterimi (`D`, `T`, `[13C]`, `²H`), faz eki (`(aq)`, `(s)`), kısaltmalar (`Me`, `Et`, `Ph`, `Ac`), yapısal/yarı açık formül işaretleri (`-`, `=`, `≡`), Unicode alt simge (`H₂O`), boşluk, kütle yüzdesi ve formül normalleştirme (Hill düzeni) kapsam dışıdır; desteklenmeyen her işaret girdiyi geçersiz yapar.

## Atom ağırlığı tablosu (bağlayıcı)

- Tablo 84 elementi kapsar: IUPAC 2021'de standart atom ağırlığı olan bütün elementler (Z = 1–83, Tc (43) ve Pm (61) hariç; Th, Pa, U). Standart atom ağırlığı olmayan elementler (Tc, Pm, Po, At, Rn, Fr, Ra, Ac ve Z ≥ 93) tabloda yoktur; formülde geçerlerse girdi geçersizdir. Kararlı izotopu olmayan elementler için kütle numarası ([98] gibi) kullanılmaz.
- Seçilen değer: IUPAC 2021 kısaltılmış tablosundaki değer. Standart atom ağırlığı aralık olarak verilen elementlerde (H, Li, B, C, N, O, Mg, Si, S, Cl, Ar, Br, Tl, Pb) aralık değil, kısaltılmış tablonun tek değeri kullanılır (ör. H `1.0080`, C `12.011`, Cl `35.45`, Pb `207.2`). Değerlerin belirsizlikleri kullanılmaz.
- Değerler aşağıda yazıldığı ondalık metin olarak kesin alınır (`1.0080` = 1.008, `207.2` = 207.2); başka bir kaynaktan ya da daha çok basamakla değiştirilemez. Tablo değişirse beceri yeni sürüm alır.

| Z | Sembol | Ağırlık | Z | Sembol | Ağırlık | Z | Sembol | Ağırlık |
|---|---|---|---|---|---|---|---|---|
| 1 | H | 1.0080 | 29 | Cu | 63.546 | 58 | Ce | 140.12 |
| 2 | He | 4.0026 | 30 | Zn | 65.38 | 59 | Pr | 140.91 |
| 3 | Li | 6.94 | 31 | Ga | 69.723 | 60 | Nd | 144.24 |
| 4 | Be | 9.0122 | 32 | Ge | 72.630 | 62 | Sm | 150.36 |
| 5 | B | 10.81 | 33 | As | 74.922 | 63 | Eu | 151.96 |
| 6 | C | 12.011 | 34 | Se | 78.971 | 64 | Gd | 157.25 |
| 7 | N | 14.007 | 35 | Br | 79.904 | 65 | Tb | 158.93 |
| 8 | O | 15.999 | 36 | Kr | 83.798 | 66 | Dy | 162.50 |
| 9 | F | 18.998 | 37 | Rb | 85.468 | 67 | Ho | 164.93 |
| 10 | Ne | 20.180 | 38 | Sr | 87.62 | 68 | Er | 167.26 |
| 11 | Na | 22.990 | 39 | Y | 88.906 | 69 | Tm | 168.93 |
| 12 | Mg | 24.305 | 40 | Zr | 91.224 | 70 | Yb | 173.05 |
| 13 | Al | 26.982 | 41 | Nb | 92.906 | 71 | Lu | 174.97 |
| 14 | Si | 28.085 | 42 | Mo | 95.95 | 72 | Hf | 178.49 |
| 15 | P | 30.974 | 44 | Ru | 101.07 | 73 | Ta | 180.95 |
| 16 | S | 32.06 | 45 | Rh | 102.91 | 74 | W | 183.84 |
| 17 | Cl | 35.45 | 46 | Pd | 106.42 | 75 | Re | 186.21 |
| 18 | Ar | 39.95 | 47 | Ag | 107.87 | 76 | Os | 190.23 |
| 19 | K | 39.098 | 48 | Cd | 112.41 | 77 | Ir | 192.22 |
| 20 | Ca | 40.078 | 49 | In | 114.82 | 78 | Pt | 195.08 |
| 21 | Sc | 44.956 | 50 | Sn | 118.71 | 79 | Au | 196.97 |
| 22 | Ti | 47.867 | 51 | Sb | 121.76 | 80 | Hg | 200.59 |
| 23 | V | 50.942 | 52 | Te | 127.60 | 81 | Tl | 204.38 |
| 24 | Cr | 51.996 | 53 | I | 126.90 | 82 | Pb | 207.2 |
| 25 | Mn | 54.938 | 54 | Xe | 131.29 | 83 | Bi | 208.98 |
| 26 | Fe | 55.845 | 55 | Cs | 132.91 | 90 | Th | 232.04 |
| 27 | Co | 58.933 | 56 | Ba | 137.33 | 91 | Pa | 231.04 |
| 28 | Ni | 58.693 | 57 | La | 138.91 | 92 | U | 238.03 |

## Formül dili

Formül hücresi 1–200 karakterlik (Unicode kod noktası) metindir ve baştan sona aşağıdaki dilbilgisine birebir uymalıdır; kırpma, büyük/küçük harf dönüşümü ya da Unicode normalleştirmesi yapılmaz.

```text
formül   := kısım ( AYRAÇ katsayı? kısım )*
kısım    := öğe+
öğe      := ( element | "(" kısım ")" | "[" kısım "]" ) sayı?
element  := [A-Z] [a-z]?          (tabloda bulunan sembol)
sayı     := [1-9] [0-9]{0,5}       (1–999999)
katsayı  := [1-9] [0-9]{0,5}       (1–999999)
AYRAÇ    := "·" (U+00B7) | "." (U+002E) | "*" (U+002A)
```

- Element sembolü bir büyük harf ve hemen ardından gelen küçük harften (varsa) oluşur; ardından küçük harf gelirse o harf daima sembolün parçasıdır (açgözlü). Sembol tabloda yoksa girdi geçersizdir; tek harfe geri düşülmez (`Xy`, `Ph` geçersiz). Harf duyarlıdır: `Co` kobalttır, `CO` karbon + oksijendir; `co`, `h2o`, `NACL` geçersizdir.
- Rakam dizisi her zaman en uzun haliyle (açgözlü) okunur ve bir bütün olarak `[1-9][0-9]{0,5}` desenine uymalıdır: `0`, `01`, `H0`, `C1234567` (7 basamak) geçersizdir. `1` açıkça yazılabilir (`H1` = `H`).
- Sayı yalnız bir elementten ya da kapanan bir gruptan hemen sonra gelir ve ondan önceki öğenin çarpanıdır. Katsayı yalnız bir AYRAÇ'tan hemen sonra gelir ve o ayraçtan sonraki bütün kısmın (bir sonraki ayraca ya da metin sonuna kadar) çarpanıdır. Başka yerdeki rakam geçersizdir: formül rakamla başlayamaz (`2H2O`, `5H2O` geçersiz), açılan parantezden hemen sonra rakam gelemez (`(2H)`, `[13C]` geçersiz).
- Gruplar: `(`…`)` ve `[`…`]`; iç içe olabilir, derinlik sınırı yoktur (karakter sınırı yeter). Her grup aynı türden kapanışla kapanır (`(H2O]` geçersiz); kapanmamış ya da fazla kapanış ve boş grup (`()`, `[]`) geçersizdir. Grubun ardındaki sayı grubun içindeki bütün atom sayılarını çarpar.
- Hidrat/katılma ayracı: `·`, `.` ya da `*`; yalnız en üst düzeyde (hiçbir grubun içinde değil) bulunabilir. Formül ayraçla başlayamaz ya da bitemez, iki ayraç yan yana olamaz, katsayıdan sonra kısım boş olamaz (`CuSO4·`, `·H2O`, `CuSO4··H2O`, `CuSO4·5`, `CuSO4·5·H2O` geçersiz). `⋅` (U+22C5), `•` (U+2022), `∙` (U+2219) ayraç değildir ve geçersizdir.
- Bir element formülde birden çok kez geçebilir; bütün geçişlerin atom sayıları toplanır (`CH3COOH`: C 2, H 4, O 2).

## Hesap ve yazım

- Her elementin toplam atom sayısı n_E, iç içe bütün çarpanların (grup sayıları ve ayraç katsayısı) çarpımıyla kesin tam sayı olarak bulunur. M = Σ n_E × A_E (A_E tablodaki değer); hesap kesin ondalık/kesirle yapılır, kayan nokta ve ara yuvarlama yoktur.
- Yazım: M, `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa: `18.015`→`18.02`) yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz: `18`). Birim yazılmaz; değer g/mol'dür.
- M her zaman > 0'dır (her formülde en az bir atom vardır); `-0` söz konusu olmaz.
- Yuvarlanmış sonucun tam kısmı 32 basamağı aşarsa girdi geçersizdir (çok katlı iç içe çarpanlarla mümkündür).
- `decimals` JSON tam sayısıdır, 0 ≤ decimals ≤ 8 (`2.0`, `"2"`, `true`, `9`, `-1` geçersiz) ve satır olmasa da doğrulanır.

## Çıkış ve ortak tablo kuralları

- Çıkış: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden, ardından `output_column`. Satır sayısı ve sırası değişmez. `output_column` girdi tablosunda zaten varsa girdi geçersizdir (`formula_column` ile aynı ad olması da bu yüzden geçersizdir).
- Satırlar bağımsızdır: aynı formül birden çok satırda gelirse her biri ayrı hesaplanır; birleştirme ya da tekilleştirme yapılmaz.
- Satırsız tablo: yalnız `output_column` adı eklenir, `rows` boş kalır.
- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir (sayı, `null` geçersiz); her satır başlık genişliğindedir. Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı; yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir (`output_column` dahil). `formula_column` tabloda vardır.
- `formula_column` hücresinde boş hücre (`""`), yalnız boşluklu hücre, başı/sonu boşluklu hücre (`"H2O "`), sekme ya da satır sonu içeren hücre geçersizdir.
- `formula_column` dışındaki sütunların hücreleri denetlenmez (boş ya da herhangi bir metin olabilir) ve aynen taşınır.
- Yinelenen JSON anahtarı §5.2 gereği `INVALID_JSON`'dur; yinelenen sütun adı geçersizdir.
- Başarı: `{"ok":true,"result":{"table": çıkış tablosu}}`, çıkış 0.
- `formula_column`'da kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: tablo sözleşmeye gömülü sabittir; kayan nokta yok; aynı girdi her ortamda bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örnek 1 (`decimals` 2; gruplar, köşeli parantez, hidrat, tam yarı):

Girdi: `{"table":{"columns":["kod","formul"],"rows":[["S1","H2O"],["S2","NaCl"],["S3","CuSO4·5H2O"],["S4","Ca(OH)2"],["S5","K4[Fe(CN)6]"]]},"formula_column":"formul","output_column":"mol_kutlesi","decimals":2}`

Hesap:
- `H2O`: 2 × 1.0080 + 15.999 = 18.015 → `18.02` (tam yarı, sıfırdan uzağa).
- `NaCl`: 22.990 + 35.45 = 58.44 → `58.44`.
- `CuSO4·5H2O`: Cu 1, S 1, O 4 + 5 × 1 = 9, H 5 × 2 = 10 → 63.546 + 32.06 + 9 × 15.999 + 10 × 1.0080 = 63.546 + 32.06 + 143.991 + 10.080 = 249.677 → `249.68`.
- `Ca(OH)2`: Ca 1, O 2, H 2 → 40.078 + 31.998 + 2.016 = 74.092 → `74.09`.
- `K4[Fe(CN)6]`: K 4, Fe 1, C 6, N 6 → 156.392 + 55.845 + 72.066 + 84.042 = 368.345 → `368.35` (tam yarı).

Çıktı: `{"ok":true,"result":{"table":{"columns":["kod","formul","mol_kutlesi"],"rows":[["S1","H2O","18.02"],["S2","NaCl","58.44"],["S3","CuSO4·5H2O","249.68"],["S4","Ca(OH)2","74.09"],["S5","K4[Fe(CN)6]","368.35"]]}}}`

Örnek 2 (`decimals` 3; `.` ayracı, harf duyarlılığı, yinelenen element):

Girdi: `{"table":{"columns":["formul","not"],"rows":[["Mg(NO3)2.6H2O",""],["Al2(SO4)3","x"],["CH3COOH",""],["Co",""],["CO",""]]},"formula_column":"formul","output_column":"M","decimals":3}`

Hesap:
- `Mg(NO3)2.6H2O`: Mg 1, N 2, O 6 + 6 = 12, H 12 → 24.305 + 28.014 + 191.988 + 12.096 = 256.403 → `256.403`.
- `Al2(SO4)3`: Al 2, S 3, O 12 → 53.964 + 96.18 + 191.988 = 342.132 → `342.132`.
- `CH3COOH`: C 2, H 4, O 2 → 24.022 + 4.032 + 31.998 = 60.052 → `60.052`.
- `Co` (kobalt): 58.933 → `58.933`. `CO`: 12.011 + 15.999 = 28.01 → `28.010`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["formul","not","M"],"rows":[["Mg(NO3)2.6H2O","","256.403"],["Al2(SO4)3","x","342.132"],["CH3COOH","","60.052"],["Co","","58.933"],["CO","","28.010"]]}}}`

Örnek 3 (`decimals` 0): `{"table":{"columns":["f"],"rows":[["C6H12O6"]]},"formula_column":"f","output_column":"M","decimals":0}` → 72.066 + 12.096 + 95.994 = 180.156 → çıktı satırı `["C6H12O6","180"]`.

Örnek 4 (geçersiz): Örnek 1'de bir formül hücresi `"h2o"`, `"H2O "`, `"2H2O"`, `"H₂O"`, `"Tc2O7"`, `"Ca(OH2"`, `"CuSO4·"`, `"Fe+3"` ya da `""` ise, veya `"decimals":9` ise, veya `"output_column":"formul"` ise çıktı `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
