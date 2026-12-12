# forging-force-estimate 0.1.0 sözleşmesi

Görev: her satırda dövme sonundaki akış gerilmesi σf, kalıp ayırma düzlemine izdüşüm alanı A ve şekil (karmaşıklık) faktörü k'den dövme kuvvetini F = k·σf·A ile newton ve kilonewton olarak hesaplar ve iki yeni sütun olarak en sona ekler. Kaynak: kalıpta dövme kuvveti tahmininin genel tanımı (kuvvet = faktör × akış gerilmesi × çapak dahil izdüşüm alanı; imalat ders kitaplarında yaygın yayımlanmıştır); bu tanımı içeren kamu malı bir belgeyi madde ve sayfa düzeyinde doğrulayarak gösteremedim, bu yüzden belge adı kaynak olarak yazılmamıştır. Birim eşdeğerliği 1 MPa = 1 N/mm² ve 1 kN = 1000 N, SI tanımlarıdır (NIST SP 811, ABD hükümeti belgesi, kamu malı). Kod alınmamıştır; yalnız tanım ve formül.

Girdi: `{"table": ortak tablo, "area_column": ad, "flow_stress": P, "shape_factor": P, "decimals": 0–8 tam sayı}`; burada P = `{"column": ad} | {"constant": ondalık metin}`; dört alanın hepsi zorunludur; başka alan yok; her P nesnesinde tam olarak bir alan (`column` ya da `constant`). Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`.

## Kapsam

- Tek işlev: bir satırın σf, A ve k değerlerinden tek kuvvet tahmini (iki birimde yazılır). σf'nin sıcaklık, şekil değiştirme ya da hızdan türetilmesi, A'nın parça geometrisinden hesaplanması, k tablosu (açık kalıp, basit/karmaşık kapalı kalıp gibi sınıflar), pres seçimi ve kapasite karşılaştırması (table-threshold-flag'in işi) kapsam dışıdır. k tablosu gömülü değildir; gerekirse önce table-join ile satıra eklenir.
- Ton-kuvvet ya da başka birim yazılmaz.

## Girdi değerleri ve birimler

- `flow_stress` σf: dövme sıcaklığında ve dövme sonundaki şekil değiştirme hızında malzemenin akış (akma) gerilmesi, MPa (= N/mm²); ondalık metin, σf > 0.
- `area_column` A: dövme sonunda parçanın kalıp ayırma düzlemine izdüşüm alanı, mm²; çapak (çapak köprüsü üzerindeki çapak dahil) alanını İÇERİR. Beceri çapak payı eklemez ya da çıkarmaz; girdi alanını olduğu gibi kullanır (çapaksız alan verilirse kuvvet düşük çıkar; beceri bunu sezmez). Ondalık metin, A > 0.
- `shape_factor` k: şekil/karmaşıklık faktörü, birimsiz; ondalık metin, k > 0 (üst sınır yoktur; değer aralığı denetlenmez, yalnız pozitiflik).
- Birim dönüşümü yoktur: σf MPa ve A mm² dışında verilirse sonuçlar yanlış çıkar; beceri birimi denetleyemez.
- `-0` sıfırdır; > 0 koşulunu sağlamaz.
- `constant` değerleri JSON metni olmalıdır (`{"constant": 120}` geçersiz) ve satır olmasa da desene ve > 0 koşuluna uyar. `column` değerleri her satırda ayrı doğrulanır ve satırdan satıra farklı olabilir.
- `decimals`: JSON tam sayısı, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `null` geçersiz); satır olmasa da doğrulanır; iki sonuç sütununa da uygulanır.

## Hesap

- F (N) = k × σf × A (MPa × mm² = N).
- F (kN) = F (N) / 1000; yuvarlanmamış kesin F (N) değerinden hesaplanır (yazılan N değerinden değil).
- Bütün adımlar kesindir (Fraction ya da kesin Decimal çarpımı; üç girdinin çarpımı en çok 24 kesir basamaklıdır ve kesin tutulur); kayan nokta ve ara yuvarlama yoktur.
- Her iki sonuç kesin değerinden bir kez, birbirinden bağımsız olarak `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `12337.325` → 2 basamakta `12337.33`) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Yuvarlanınca sıfır kalan sonuç `0`, `0.00` gibi yazılır ve geçerlidir; `-0` yazılmaz.
- 32 tam basamak sınırı: yuvarlanmış `force_n` değerinin tam kısmı 32 basamağı aşarsa (≥ 10^32; yuvarlamayla 10^32'ye ulaşma dahil) girdi geçersizdir (`force_kn` her zaman daha küçüktür).

## Çıkış

- Çıkış tablosu: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden (`120.0` yine `120.0`), ardından sabit adlı `force_n`, sonra `force_kn`. Satır sayısı ve sırası değişmez.
- `force_n` ya da `force_kn` adı girdi tablosunda varsa girdi geçersizdir.
- Satırlar bağımsızdır: aynı parça adı ya da birebir aynı satır birden çok kez gelirse her biri ayrı hesaplanır; anahtar teklik denetimi, birleştirme ya da toplama yoktur.
- Satırsız tablo: yalnız `force_n` ve `force_kn` sütun adları eklenir, `rows` boş kalır. Sabitler, adı geçen sütunların varlığı, ad çakışmaları ve `decimals` yine denetlenir.

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir.
- Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı (`A` ile `a` farklı sütundur); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Boş ad (`""`) geçersizdir.
- Sütun olarak verilen bütün adlar (`area_column` ve `column` biçimindekiler) tabloda vardır ve birbirinden farklıdır (aynı sütun iki parametreye verilemez).
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir, `007` = 7; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Adı geçen sayı sütunlarında boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 4"`), `+4`, `.5`, `4.`, `4,5`, `1e2` desene uymaz ve geçersizdir; varsayılan değer yoktur.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); yinelenen sütun adı geçersizdir.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: kesin aritmetik; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örnek 1 (σf sabit, k sütundan, `decimals` 2):

Girdi: `{"table":{"columns":["parca","A","k"],"rows":[["D1","4500","6"],["D2","1250.5","8.5"]]},"area_column":"A","flow_stress":{"constant":"120"},"shape_factor":{"column":"k"},"decimals":2}`

Hesap:
- D1: F = 6 × 120 × 4500 = 3240000 N → `3240000.00`; kN = 3240 → `3240.00`.
- D2: F = 8.5 × 120 × 1250.5 = 1020 × 1250.5 = 1275510 N → `1275510.00`; kN = 1275.51 → `1275.51`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["parca","A","k","force_n","force_kn"],"rows":[["D1","4500","6","3240000.00","3240.00"],["D2","1250.5","8.5","1275510.00","1275.51"]]}}}`, çıkış 0.

Örnek 2 (hepsi sütundan, `decimals` 2; N sonucunda tam yarı):

Girdi: `{"table":{"columns":["no","sf","alan","faktor"],"rows":[["X1","100.1","49.3","2.5"]]},"area_column":"alan","flow_stress":{"column":"sf"},"shape_factor":{"column":"faktor"},"decimals":2}`

Hesap: F = 2.5 × 100.1 × 49.3 = 250.25 × 49.3 = 12337.325 N → `12337.33` (tam yarı, sıfırdan uzağa); kN = 12.337325 → `12.34`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["no","sf","alan","faktor","force_n","force_kn"],"rows":[["X1","100.1","49.3","2.5","12337.33","12.34"]]}}}`, çıkış 0.

Örnek 3 (`decimals` 0): A `4500`, σf sabit `45`, k sabit `1.2` → F = 1.2 × 45 × 4500 = 243000 N → `243000`; kN = 243 → `243` (nokta yazılmaz).

Örnek 4 (satırsız): Örnek 1'in `rows` alanı `[]` → `{"ok":true,"result":{"table":{"columns":["parca","A","k","force_n","force_kn"],"rows":[]}}}`, çıkış 0. Satırsız olsa da `flow_stress` `{"constant":"0"}` ya da `{"constant":"-120"}` INVALID_INPUT verir.

Örnek 5 (geçersiz; her biri INVALID_INPUT, çıkış 2): A, σf ya da k hücresi `"0"`, `"-0"`, `"-3"`, `""`, `" 6"`, `"8,5"`; P nesnesinde iki alan ya da hiç alan yok; `area_column` ile `shape_factor.column` aynı ad; tabloda `force_n` ya da `force_kn` adlı sütun var; `decimals` `9`, `-1` ya da `2.0`; fazladan alan (ör. `"unit":"tonf"`); A `"10000000000000000000000000000"` (10^28), σf `"10000"`, k `"1"` (F = 10^32, 33 tam basamak).
