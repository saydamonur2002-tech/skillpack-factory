# chemical-equation-balance 0.1.0 sözleşmesi

Görev: her satırda bir sütundaki katsayısız tepkime denkleminin katsayılarını kütle (atom) korunumundan kesin rasyonel cebirle en küçük pozitif tam sayılar olarak bulur ve denkleştirilmiş denklemi tek yeni sütun olarak en sona ekler. Kaynak: kütlenin korunumu ilkesi ve tepkimenin matris yöntemiyle denkleştirilmesi: her element için Σ (girenlerde katsayı × atom sayısı) = Σ (ürünlerde katsayı × atom sayısı) doğrusal homojen denklem sistemi kurulur, katsayı vektörü bu sistemin rasyonel sıfır uzayından (null space) bulunur (kamuya açık yöntem tanımı: G. R. Blakley, "Chemical equation balancing", J. Chem. Educ. 59 (1982) 728; yalnız yöntemin tanımı kullanılır). Kod alınmamıştır; yalnız tanım ve formül.

Girdi: `{"table": ortak tablo, "equation_column": ad, "output_column": ad}`; üç alanın hepsi zorunlu, başka alan yok.

Kapsam: yalnız nötr türlerden oluşan, katsayısız yazılmış tek tepkimenin atom korunumuyla denkleştirilmesi. İyon yükü ve elektron (`Fe+3`, `e-`), yükseltgenme basamağı, faz eki (`(aq)`, `(g)`), ok üstü koşullar, tersinir ok (`<->`, `⇌`), türün kendisinin doğruluğu (gerçekte oluşup oluşmadığı) ve mol kütlesi hesabı kapsam dışıdır.

## Denklem metni

Denklem hücresi 1–1000 karakterlik (Unicode kod noktası) metindir; kırpma, büyük/küçük harf dönüşümü ya da Unicode normalleştirmesi yapılmaz (yalnız aşağıda tanımlanan tür kırpması vardır).

- Ok: hücrede tam olarak bir ok bulunur; ok `->` (yan yana iki karakter), `=` ya da `→` (U+2192) olabilir. Bu okun dışında hücrede `-`, `>`, `=`, `→` karakterlerinden herhangi biri geçerse girdi geçersizdir (`H2 + O2 => H2O`, `H2 + O2 -->H2O`, `O3 = O2 = O`, `H2 + O2 <-> H2O` geçersiz). Okun solu girenler, sağı ürünlerdir.
- Her taraf `+` karakterlerinden bölünür; her parça bir türdür. Her parçanın başındaki ve sonundaki boşluk karakterleri (yalnız U+0020) atılır; kalan metin türün yazımıdır. Kırpmadan sonra boş kalan parça geçersizdir (`H2 + + O2`, `+ H2 -> H2O`, `H2 + -> H2O`, `-> H2O`). Tür yazımının içinde boşluk kalırsa (`H 2`) ya da hücrede sekme, satır sonu, U+00A0 gibi başka boşluk karakteri varsa girdi geçersizdir.
- Her tarafta en az bir tür bulunur. Aynı tür yazımı (birebir dizgi eşitliği) denklemde iki kez geçerse — aynı tarafta ya da iki tarafta — girdi geçersizdir. Aynı bileşimi farklı yazan türler (`OH2` ile `H2O`) ayrı türdür ve hesapta ayrı sütun olur.
- Türlerin önünde girdi katsayısı yazılamaz: tür yazımı rakamla başlayamaz (`2H2 + O2 -> 2H2O` geçersiz).

## Tür formül dili

Her tür yazımı aşağıdaki dilbilgisine birebir uymalıdır:

```text
formül   := kısım ( AYRAÇ katsayı? kısım )*
kısım    := öğe+
öğe      := ( element | "(" kısım ")" | "[" kısım "]" ) sayı?
element  := [A-Z] [a-z]?          (aşağıdaki 118 sembolden biri)
sayı     := [1-9] [0-9]{0,5}       (1–999999)
katsayı  := [1-9] [0-9]{0,5}       (1–999999)
AYRAÇ    := "·" (U+00B7) | "." (U+002E) | "*" (U+002A)
```

- Element sembolleri (IUPAC adlandırması, 118 element): H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm Bk Cf Es Fm Md No Lr Rf Db Sg Bh Hs Mt Ds Rg Cn Nh Fl Mc Lv Ts Og. Listede olmayan sembol geçersizdir (`D`, `T`, `Me`, `Xy`).
- Sembol bir büyük harf ve hemen ardından gelen küçük harften (varsa) oluşur; ardından küçük harf gelirse o harf daima sembolün parçasıdır (açgözlü), tek harfe geri düşülmez. Harf duyarlıdır: `Co` kobalt, `CO` karbon + oksijen; `h2`, `NACL` geçersiz.
- Rakam dizisi her zaman en uzun haliyle okunur ve bir bütün olarak `[1-9][0-9]{0,5}` desenine uymalıdır (`0`, `01`, 7 basamak geçersiz; `1` yazılabilir). Sayı yalnız bir elementten ya da kapanan gruptan hemen sonra gelir ve o öğeyi çarpar. Katsayı yalnız bir AYRAÇ'tan hemen sonra gelir ve ayraçtan sonraki bütün kısmı (bir sonraki ayraca ya da tür sonuna kadar) çarpar. Başka yerdeki rakam geçersizdir.
- Gruplar `(`…`)` ve `[`…`]`; iç içe olabilir; her grup aynı türden kapanışla kapanır; kapanmamış, fazla kapanış ve boş grup geçersizdir.
- Ayraç (`·`, `.`, `*`) yalnız en üst düzeyde bulunur; tür ayraçla başlayamaz ya da bitemez, iki ayraç yan yana olamaz, katsayıdan sonra kısım boş olamaz. `⋅` (U+22C5), `•`, `∙` geçersizdir.
- Tür yazımı için hücre sınırı dışında ayrı uzunluk sınırı yoktur.
- Bir türdeki her elementin atom sayısı, iç içe bütün çarpanların çarpımlarının toplamıdır (kesin tam sayı; `CuSO4·5H2O`: Cu 1, S 1, O 9, H 10).

## Hesap

- Türler sırasıyla numaralanır: önce girenler soldan sağa, sonra ürünler soldan sağa (j = 1…m). Elementler herhangi bir sırayla alınabilir (sonuç sıraya bağlı değildir). Her element E için satırı a_E,j = (j giren ise +1, ürün ise −1) × (j türündeki E atom sayısı) olan A matrisi kurulur.
- A x = 0 sisteminin rasyonel çözüm uzayı kesin kesirle (ör. Fraction ile Gauss–Jordan indirgemesi) bulunur; kayan nokta yoktur.
  - Çözüm uzayının boyutu 0 ise (yalnız x = 0) denklem çözümsüzdür: girdi geçersizdir (`H2 -> O2`, `H2O -> H2O2`).
  - Boyutu 2 ya da daha büyükse tek çözüm yoktur (bağımsız iki ya da daha çok tepkimenin karışımı): girdi geçersizdir (`H2 + O2 -> H2O + H2O2`).
  - Boyutu tam 1 ise taban vektörü v'nin bütün bileşenleri sıfırdan farklı ve aynı işaretli olmalıdır; değilse (bir tür katsayısı 0 ya da işaretler karışık) pozitif çözüm yoktur: girdi geçersizdir (`NaCl -> Na + Cl2 + K`: K katsayısı 0).
  - Geçerli durumda v pozitif yapılır, paydaların en küçük ortak katıyla çarpılıp bileşenlerin en büyük ortak böleniyle bölünür: sonuç, ortak böleni 1 olan en küçük pozitif tam sayı katsayılarıdır ve tektir.
- Bir katsayının ondalık yazımı 32 basamağı aşarsa girdi geçersizdir.

## Çıkış

- Denkleştirilmiş denklem metni: türler girdideki sırayla ve kırpılmış yazımlarıyla aynen; katsayı 1 değilse türün hemen önüne boşluksuz ondalıksız tam sayı olarak yazılır (`2H2O`, `3(NH4)2SO4`, `2CuSO4·5H2O`), 1 ise yazılmaz. Aynı taraftaki türler `" + "` (boşluk, artı, boşluk) ile, taraflar girdideki ok ne olursa olsun `" -> "` (boşluk, `->`, boşluk) ile birleştirilir. Başta ve sonda boşluk yoktur.
- Çıkış tablosu: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden, ardından `output_column`. Satır sayısı ve sırası değişmez. `output_column` girdi tablosunda zaten varsa girdi geçersizdir.
- Satırlar bağımsızdır: aynı denklem birden çok satırda gelirse her biri ayrı denkleştirilir.
- Satırsız tablo: yalnız `output_column` adı eklenir, `rows` boş kalır.

## Ortak tablo kuralları

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir (sayı, `null` geçersiz); her satır başlık genişliğindedir. Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı; yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir (`output_column` dahil). `equation_column` tabloda vardır.
- `equation_column` hücresinde boş hücre (`""`) ve yalnız boşluklu hücre geçersizdir (ok yoktur ya da tür boştur). Okun ve `+`'nın çevresindeki U+0020 boşlukları serbesttir (`H2+O2->H2O` ile `H2 + O2 -> H2O` aynı sonucu verir).
- `equation_column` dışındaki sütunların hücreleri denetlenmez (boş ya da herhangi bir metin olabilir) ve aynen taşınır.
- Yinelenen JSON anahtarı §5.2 gereği `INVALID_JSON`'dur; yinelenen sütun adı geçersizdir.
- Başarı: `{"ok":true,"result":{"table": çıkış tablosu}}`, çıkış 0.
- `equation_column`'da kurala uymayan, çözümsüz ya da tek çözümü olmayan tek bir denklem bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: sonuç tektir ve kesin aritmetikle bulunur; aynı girdi her ortamda bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örnek 1:

Girdi: `{"table":{"columns":["no","tepkime"],"rows":[["1","H2 + O2 -> H2O"],["2","C3H8 + O2 = CO2 + H2O"],["3","Fe+O2→Fe2O3"],["4","O2 -> O3"]]},"equation_column":"tepkime","output_column":"denk"}`

Hesap:
- 1: H: 2a = 2c; O: 2b = c → v = (1, 1/2, 1) → ×2 → (2, 1, 2).
- 2: C: 3a = c; H: 8a = 2d; O: 2b = 2c + d → a = 1: c = 3, d = 4, b = 5 → (1, 5, 3, 4).
- 3: Fe: a = 2c; O: 2b = 3c → c = 2: a = 4, b = 3 → (4, 3, 2). Boşluksuz yazım ve `→` oku geçerlidir; çıkışta `" + "` ve `" -> "` yazılır.
- 4: O: 2a = 3b → (3, 2).

Çıktı: `{"ok":true,"result":{"table":{"columns":["no","tepkime","denk"],"rows":[["1","H2 + O2 -> H2O","2H2 + O2 -> 2H2O"],["2","C3H8 + O2 = CO2 + H2O","C3H8 + 5O2 -> 3CO2 + 4H2O"],["3","Fe+O2→Fe2O3","4Fe + 3O2 -> 2Fe2O3"],["4","O2 -> O3","3O2 -> 2O3"]]}}}`

Örnek 2 (gruplar, hidrat, büyük katsayılar):

Girdi: `{"table":{"columns":["tepkime"],"rows":[["KMnO4 + HCl -> KCl + MnCl2 + H2O + Cl2"],["(NH4)2SO4 + NaOH -> Na2SO4 + NH3 + H2O"],["CuSO4·5H2O -> CuSO4 + H2O"]]},"equation_column":"tepkime","output_column":"denk"}`

Hesap:
- KMnO4: türler a…f. K: a = c; Mn: a = d; O: 4a = e; H: b = 2e; Cl: b = c + 2d + 2f. a = 2: c = 2, d = 2, e = 8, b = 16, 16 = 2 + 4 + 2f → f = 5 → (2, 16, 2, 2, 8, 5).
- (NH4)2SO4 (N 2, H 8, S 1, O 4); türler a, b, c, d, e sırasıyla (NH4)2SO4, NaOH, Na2SO4, NH3, H2O. S: a = c; Na: b = 2c; N: 2a = d; O: 4a + b = 4c + e; H: 8a + b = 3d + 2e. a = 1: c = 1, b = 2, d = 2, e = 2 (O: 4 + 2 = 4 + 2 ✓; H: 8 + 2 = 6 + 4 ✓) → (1, 2, 1, 2, 2).
- CuSO4·5H2O (Cu 1, S 1, O 9, H 10): Cu: a = b; H: 10a = 2c → c = 5a; O: 9a = 4b + c ✓ → (1, 1, 5).

Çıktı: `{"ok":true,"result":{"table":{"columns":["tepkime","denk"],"rows":[["KMnO4 + HCl -> KCl + MnCl2 + H2O + Cl2","2KMnO4 + 16HCl -> 2KCl + 2MnCl2 + 8H2O + 5Cl2"],["(NH4)2SO4 + NaOH -> Na2SO4 + NH3 + H2O","(NH4)2SO4 + 2NaOH -> Na2SO4 + 2NH3 + 2H2O"],["CuSO4·5H2O -> CuSO4 + H2O","CuSO4·5H2O -> CuSO4 + 5H2O"]]}}}`

Örnek 3 (geçersiz): bir denklem hücresi `"H2 + O2 -> H2O + H2O2"` (çözüm uzayı 2 boyutlu), `"H2 -> O2"` (yalnız sıfır çözüm), `"NaCl -> Na + Cl2 + K"` (K katsayısı 0), `"2H2 + O2 -> 2H2O"` (girdi katsayısı), `"H2 + H2 -> H4"` ya da `"H2 + O2 -> H2O + H2"` (yinelenen tür), `"H2 + O2 <-> H2O"`, `"Fe+3 + e- -> Fe+2"`, `"h2 + o2 -> h2o"` ya da `""` ise çıktı `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
