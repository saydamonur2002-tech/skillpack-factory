# bend-allowance 0.1.0 sözleşmesi

Görev: her satırda sac kalınlığı, büküm açısı, iç yarıçap ve K faktöründen tek bir bükümün büküm payını (BA) ve iki düz flanş boyuyla açınım boyunu hesaplar ve iki yeni sütun olarak en sona ekler. Kaynak: büküm payı tanımı, tarafsız eksenin büküm bölgesindeki yay uzunluğu (FAA-H-8083-31, Aviation Maintenance Technician Handbook – Airframe, sac metal yapı onarımı bölümü: büküm payı, büküm teğet çizgileri ve düz boy kavramları; ABD federal yayını, kamu malı). Tarafsız eksenin yeri K faktörüyle genel biçimde verilir: BA = A·π/180·(R + K·T). Kod alınmamıştır; yalnız tanım ve formül.

Girdi: `{"table": ortak tablo, "thickness": D, "angle": D, "inner_radius": D, "k_factor": D, "flange_1": D, "flange_2": D, "decimals": 0–8 tam sayı}`; burada her D `{"column": ad} | {"constant": ondalık metin}` nesnesidir ve tam olarak bir alan taşır; yedi alanın hepsi zorunlu, başka alan yok. Sütun olarak verilen bütün adlar birbirinden farklıdır (iki flanş aynı sütunu gösteremez; eşit flanşlar için iki sütun ya da iki sabit verilir).

Kapsam: tek büküm, tek satır. Birden çok bükümlü parçanın toplamı (table-group-sum), K faktörünün malzeme/kalıp tablosundan seçimi, geri esneme ve bükme kesintisi (bend deduction) kapsam dışıdır.

## Girdi değerleri ve birimler

- `thickness` T: sac kalınlığı, mm; ondalık metin, > 0.
- `angle` A: büküm açısı, derece; sacın döndürüldüğü açıdır (düz sac 0°, L büküm 90°), iç açı (parçanın iki flanşı arasındaki açı) değildir; iç açısı 135° olan büküm için A = 45 verilir, beceri dönüştürmez. 0 < A ≤ 180 (`180` dahil, `0` ve `180.01` geçersiz).
- `inner_radius` R: iç büküm yarıçapı, mm; ondalık metin, ≥ 0 (`0` keskin büküm olarak geçerlidir).
- `k_factor` K: tarafsız eksenin iç yüzeyden uzaklığının kalınlığa oranı; ondalık metin, 0 ≤ K ≤ 1 (`0` ve `1` dahil; tarafsız eksen sac kalınlığının içindedir).
- `flange_1` L1, `flange_2` L2: düz flanş boyları, mm; ondalık metin, ≥ 0.
- `-0` sıfırdır: ≥ 0 koşullu alanlarda (R, K, L1, L2) 0 olarak geçerlidir, > 0 koşullu alanlarda (T, A) geçersizdir.
- `decimals`: JSON tam sayısı 0–8 (`2.0`, `"2"`, `true` geçersiz); satır olmasa da doğrulanır.
- Sabit (`constant`) değerler JSON metni olmalıdır (`{"constant": 90}` geçersiz) ve satır olmasa da desene ve değer kurallarına uyar.

## Flanş boylarının anlamı (bağlayıcı)

- L1 ve L2 **dış ölçü değildir**. Her biri büküm teğet çizgisinden flanşın serbest kenarına kadar olan **düz bacak boyudur** (büküm bölgesi hariç, sacın düz kalan kısmı). Açınım boyu bu tanımla doğrudan L1 + BA + L2'dir.
- Dış ölçü (dış kalıp çizgisi, mold line, sanal keskin köşeye kadar) ya da iç ölçü verilmez; bu dönüşüm (geri çekme, setback = (R + T)·tan(A/2) dış ölçü için) trigonometri gerektirir ve bu becerinin işi değildir. 90° büküm ve dış ölçü için düz bacak L = dış ölçü − (R + T) olup kullanıcı bunu zincirde önceden (ör. table-column-subtract) hesaplar; beceri dış ölçüyü sezmez ve düzeltmez.

## Hesap

- π = 3.14159265358979323846 (20 kesir basamaklı sabit ondalık; tam bu kesin kesir olarak kullanılır, matematik kütüphanesinin π'si kullanılmaz).
- BA (mm) = A × π / 180 × (R + K × T).
- Açınım boyu (mm) = L1 + L2 + BA; BA'nın yuvarlanmamış kesin değeri kullanılır (yazılan BA'dan değil). Bu yüzden yazılan açınım boyu, yazılan L1 + L2 + yazılan BA toplamından son basamakta farklı olabilir; doğru olan kesin değerden yuvarlanandır.
- Bütün ara adımlar kesin kesirdir (Fraction ya da eşdeğer kesin ondalık); kayan nokta ve ara yuvarlama yoktur.
- Her iki sonuç kesin değerinden bir kez `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa; tam yarı yalnız sabit π ile hesaplanan kesin değer tam yarıysa olur; R = 0 ve K = 0 ise BA = 0'dır) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Yuvarlanınca sıfır kalırsa `0`, `0.00` vb. yazılır; `-0` yazılmaz.
- Yuvarlanmış sonuçlardan birinin tam kısmı 32 basamağı aşarsa (yuvarlamayla 10^32'ye ulaşma dahil) girdi geçersizdir.

## Çıkış

- Başarı: `{"ok":true,"result":{"table": çıkış tablosu}}`, çıkış 0.
- Çıkış tablosu: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden (`2.0` yine `2.0`), ardından sabit adlı `bend_allowance_mm`, sonra `flat_length_mm`. Satır sayısı ve sırası değişmez. `bend_allowance_mm` ya da `flat_length_mm` adı girdi tablosunda varsa girdi geçersizdir.
- Satırlar bağımsızdır: aynı parça kodu ya da birebir aynı satır birden çok kez gelirse her biri ayrı hesaplanır; birleştirme ya da toplama yoktur.
- Bütün değerler sabit verilse de her satır için aynı sonuç ayrı yazılır.
- Satırsız tablo: yalnız `bend_allowance_mm` ve `flat_length_mm` sütun adları eklenir, `rows` boş kalır. Sabitler, adı geçen sütunların varlığı ve `decimals` yine denetlenir.

## Ortak kurallar ve geçersizlik

- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Adı geçen sütunlarda boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 2"`), `+2`, `.5`, `2.`, `2,5`, `1e2` desene uymaz ve geçersizdir.
- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir. Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı (`T` ile `t` farklıdır); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Adı geçen sütunlar tabloda vardır.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Yinelenen JSON anahtarı §5.2 gereği `INVALID_JSON`'dur; yinelenen sütun adı geçersizdir.
- Adı geçen sütunlarda kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: kesin aritmetik, sabit π; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örnek 1 (açı ve K sabit, `decimals` 2):

Girdi: `{"table":{"columns":["parca","T","R","L1","L2"],"rows":[["B1","2","2","50","30"]]},"thickness":{"column":"T"},"angle":{"constant":"90"},"inner_radius":{"column":"R"},"k_factor":{"constant":"0.33"},"flange_1":{"column":"L1"},"flange_2":{"column":"L2"},"decimals":2}`

Hesap: BA = 90 × π / 180 × (2 + 0.33 × 2) = π/2 × 2.66 = 1.33π = 1.33 × 3.14159265358979323846 = 4.1783182292744250071518 → `4.18`. Açınım = 50 + 30 + 4.1783182292744250071518 = 84.1783182292744250071518 → `84.18`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["parca","T","R","L1","L2","bend_allowance_mm","flat_length_mm"],"rows":[["B1","2","2","50","30","4.18","84.18"]]}}}`

Örnek 2 (hepsi sütundan, `decimals` 3; ikinci satırda açınım kesin BA'dan yuvarlanır):

Girdi: `{"table":{"columns":["parca","T","A","R","K","L1","L2"],"rows":[["B2","3","45","0","0.5","20","20"],["B3","1.2","120","1.5","0.44","35.5","12.25"]]},"thickness":{"column":"T"},"angle":{"column":"A"},"inner_radius":{"column":"R"},"k_factor":{"column":"K"},"flange_1":{"column":"L1"},"flange_2":{"column":"L2"},"decimals":3}`

Hesap:
- B2: BA = 45 × π / 180 × (0 + 0.5 × 3) = π/4 × 1.5 = 0.375π = 1.1780972450961724644225 → `1.178`. Açınım = 40 + 1.1780972450961724644225 = 41.1780972450961724644225 → `41.178`.
- B3: BA = 120 × π / 180 × (1.5 + 0.44 × 1.2) = (2/3)π × 2.028 = 1.352π = 4.24743326765340045839792 → `4.247`. Açınım = 35.5 + 12.25 + 4.24743326765340045839792 = 51.99743326765340045839792 → `51.997`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["parca","T","A","R","K","L1","L2","bend_allowance_mm","flat_length_mm"],"rows":[["B2","3","45","0","0.5","20","20","1.178","41.178"],["B3","1.2","120","1.5","0.44","35.5","12.25","4.247","51.997"]]}}}`

Örnek 3 (geçersiz): Örnek 2'de B2'nin `A` hücresi `"0"` ya da `"180.5"` ise; `K` hücresi `"1.01"` ise; `T` hücresi `"-0"` ise; ya da `"flange_2":{"column":"L1"}` verilirse (aynı sütun iki kez) çıktı `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
