# casting-pour-weight 0.1.0 sözleşmesi

Görev: her satırda döküm (parça) ağırlığı ve döküm veriminden dökülecek metal ağırlığını ve besleyici+yolluk payını, ergitme kaybı verilmişse ergitilecek metal ağırlığını da kg olarak hesaplar ve yeni sütunlar olarak en sona ekler. Kaynak: genel dökümhane tanımları; döküm verimi (yield) = parça ağırlığı / dökülen metal ağırlığı × 100, ergitme kaybı = ergitilen metalden kaybolan kısmın ergitilen metale oranı × 100. Bu tanımları içeren kamu malı bir ABD hükümeti belgesini madde ve sayfa düzeyinde doğrulayarak gösteremedim; bu yüzden belge adı kaynak olarak yazılmamıştır. Kod alınmamıştır; yalnız tanım ve formül.

Girdi: `{"table": ortak tablo, "weight_column": ad, "yield": P, "melt_loss": P, "decimals": 0–8 tam sayı}`; burada P = `{"column": ad} | {"constant": ondalık metin}`; `melt_loss` isteğe bağlıdır, diğerleri zorunludur; başka alan yok; her P nesnesinde tam olarak bir alan (`column` ya da `constant`). Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`.

## Kapsam

- Tek işlev: bir satırın parça ağırlığı, verimi ve (varsa) ergitme kaybından o satırın dökülecek, pay ve ergitilecek metal ağırlıkları. Besleyici boyutlandırma, yolluk tasarımı, kalıp başına parça sayısı ile çarpma, toplamlar (table-group-sum), maliyet (table-column-multiply) kapsam dışıdır.
- Verim ve ergitme kaybı tablosu gömülü değildir; malzeme ya da yönteme göre değer gerekiyorsa önce table-join ile satıra eklenir.
- Birim kg'dır; beceri birim dönüşümü yapmaz ve birimi denetleyemez (girdi g verilirse sonuçlar da g çıkar, sütun adları yine `_kg` olur).

## Girdi değerleri

- `weight_column` W: döküm (bitmiş ham parça) ağırlığı, kg; ondalık metin, W > 0.
- `yield` Y: döküm verimi, yüzde (`62.5` = %62,5); ondalık metin, 0 < Y ≤ 100 (`100` dahil: pay 0 olur; `0` ve `100.01` geçersiz).
- `melt_loss` L: ergitme kaybı, yüzde, ergitilen (ocağa şarj edilen) metale göre; ondalık metin, 0 ≤ L < 100 (`0` dahil: ergitilecek = dökülecek; `100` geçersiz). Kaybın dökülen metale göre tanımı modellenmez.
- `-0` sıfırdır: W ve Y için > 0 koşulunu sağlamaz, L için `0` sayılır.
- `constant` değerleri JSON metni olmalıdır (`{"constant": 62.5}` geçersiz) ve satır olmasa da desene ve aralığa uyar. `column` değerleri her satırda ayrı doğrulanır ve satırdan satıra farklı olabilir.
- `decimals`: JSON tam sayısı, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `null` geçersiz); satır olmasa da doğrulanır.

## Hesap

- Dökülecek metal P = W × 100 / Y.
- Besleyici+yolluk payı R = P − W (besleyiciler, yolluklar, döküm ağzı ve parçaya ait olmayan her dökülen metal; ayrıntılı dağıtım yapılmaz).
- Ergitilecek metal M = P × 100 / (100 − L) (yalnız `melt_loss` verilmişse).
- Bütün ara adımlar kesin kesirdir (Fraction ya da eşdeğer kesin aritmetik; bölmeler sonlu bir Decimal bağlamına yapılmaz); kayan nokta ve ara yuvarlama yoktur. R ve M, P'nin yuvarlanmamış kesin değerinden hesaplanır (yazılan değerden değil).
- Her sonuç kesin değerinden bir kez, birbirinden bağımsız olarak `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `1.005` → 2 basamakta `1.01`) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Bu yüzden yazılan `pour_kg` − W, yazılan `feeder_gating_kg` ile son basamakta farklı olabilir; bu sözleşmeye uygundur. Sıfır sonuç `0`, `0.00` gibi yazılır; `-0` yazılmaz (R ≥ 0 olduğundan eksi sonuç çıkmaz).
- 32 tam basamak sınırı: yuvarlanmış sonuçlardan birinin tam kısmı 32 basamağı aşarsa (≥ 10^32; yuvarlamayla 10^32'ye ulaşma dahil) girdi geçersizdir.

## Çıkış

- Çıkış tablosu: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden (`12.50` yine `12.50`), ardından sabit adlı `pour_kg`, `feeder_gating_kg` ve yalnız `melt_loss` verilmişse `melt_kg`. Satır sayısı ve sırası değişmez.
- `melt_loss` yoksa `melt_kg` sütunu yazılmaz (kayıp 0 varsayılmaz); bu durumda girdi tablosunda `melt_kg` adlı sütun bulunması serbesttir ve sütun aynen taşınır.
- Yazılacak sabit adlardan biri (`melt_kg` yalnız `melt_loss` verilmişse) girdi tablosunda varsa girdi geçersizdir.
- Satırlar bağımsızdır: aynı parça adı ya da birebir aynı satır birden çok kez gelirse her biri ayrı hesaplanır; anahtar teklik denetimi, birleştirme ya da toplama yoktur.
- Satırsız tablo: yalnız yeni sütun adları eklenir, `rows` boş kalır. Sabitler, adı geçen sütunların varlığı, ad çakışmaları ve `decimals` yine denetlenir.

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir.
- Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı (`W` ile `w` farklı sütundur); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Boş ad (`""`) geçersizdir.
- Sütun olarak verilen bütün adlar (`weight_column` ve `column` biçimindekiler) tabloda vardır ve birbirinden farklıdır (aynı sütun iki parametreye verilemez).
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir, `007` = 7; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Adı geçen sayı sütunlarında boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 4"`), `+4`, `.5`, `4.`, `4,5`, `1e2` desene uymaz ve geçersizdir; varsayılan değer yoktur.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); yinelenen sütun adı geçersizdir.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: kesin aritmetik; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örnek 1 (verim ve kayıp sabit, `decimals` 2):

Girdi: `{"table":{"columns":["parca","w"],"rows":[["P1","12.5"],["P2","7"],["P3","3.3"]]},"weight_column":"w","yield":{"constant":"62.5"},"melt_loss":{"constant":"4"},"decimals":2}`

Hesap:
- P1: P = 12.5 × 100 / 62.5 = 20 → `20.00`; R = 20 − 12.5 = 7.5 → `7.50`; M = 20 × 100 / 96 = 20.8333… → `20.83`.
- P2: P = 700 / 62.5 = 11.2 → `11.20`; R = 4.2 → `4.20`; M = 1120 / 96 = 11.6666… → `11.67`.
- P3: P = 330 / 62.5 = 5.28 → `5.28`; R = 1.98 → `1.98`; M = 528 / 96 = 5.5 → `5.50`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["parca","w","pour_kg","feeder_gating_kg","melt_kg"],"rows":[["P1","12.5","20.00","7.50","20.83"],["P2","7","11.20","4.20","11.67"],["P3","3.3","5.28","1.98","5.50"]]}}}`, çıkış 0.

Örnek 2 (verim sütundan, kayıp yok, `decimals` 2; tam yarı ve bağımsız yuvarlama; verim 100):

Girdi: `{"table":{"columns":["kod","W","Y"],"rows":[["A","45","70"],["B","0.804","80"],["C","2.5","100"]]},"weight_column":"W","yield":{"column":"Y"},"decimals":2}`

Hesap:
- A: P = 4500 / 70 = 64.285714… → `64.29`; R = 19.285714… → `19.29`.
- B: P = 80.4 / 80 = 1.005 → `1.01` (tam yarı, sıfırdan uzağa); R = 1.005 − 0.804 = 0.201 → `0.20` (yazılan `1.01` − 0.804 = 0.206 değil; R kesin P'den hesaplanır).
- C: P = 250 / 100 = 2.5 → `2.50`; R = 0 → `0.00`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["kod","W","Y","pour_kg","feeder_gating_kg"],"rows":[["A","45","70","64.29","19.29"],["B","0.804","80","1.01","0.20"],["C","2.5","100","2.50","0.00"]]}}}`, çıkış 0.

Örnek 3 (satırsız): Örnek 1'in `rows` alanı `[]` → `{"ok":true,"result":{"table":{"columns":["parca","w","pour_kg","feeder_gating_kg","melt_kg"],"rows":[]}}}`, çıkış 0. Satırsız olsa da `yield` `{"constant":"0"}` ya da `melt_loss` `{"constant":"100"}` INVALID_INPUT verir.

Örnek 4 (geçersiz; her biri INVALID_INPUT, çıkış 2): W hücresi `"0"`, `"-0"`, `""`, `" 12"`, `"12,5"`; Y hücresi `"0"` ya da `"100.01"`; L `"100"` ya da `"-1"`; P nesnesinde iki alan (`{"column":"Y","constant":"70"}`) ya da hiç alan yok; `weight_column` ile `yield.column` aynı ad; tabloda `pour_kg` adlı sütun var; `melt_loss` verilmiş ve tabloda `melt_kg` var; `decimals` `9`, `-1` ya da `2.0`; fazladan alan; W `99999999999999999999999999999999` ile Y `"1"` (P = 10^34'e yakın, 32 tam basamağı aşar).
