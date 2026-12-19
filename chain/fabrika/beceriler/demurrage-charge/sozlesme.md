# demurrage-charge 0.1.0 sözleşmesi

Görev: her satırda (bir konteyner ya da çağrı) kullanılan günden serbest günü düşerek ücretli günü ve ücretli günlere kademeli günlük ücreti blok modeliyle uygulayarak demuraj bedelini hesaplar ve iki yeni sütun olarak en sona ekler. Kaynak: demurajın genel tanımı, serbest süreyi aşan kullanım için gün başına alınan ücret (ör. ABD Federal Denizcilik Komisyonu yorum kuralı 46 CFR 545.5; ABD hükümeti belgesi, kamu malı); kademe hesabı genel blok tarifesi aritmetiğidir. Tanım kendi sözlerimizle yazılmıştır; çarter parti formlarından ya da ticari tarifelerden metin alınmaz.

Girdi: `{"table": ortak tablo, "id_column": ad, "days_column": ad, "free_days": ondalık metin, "free_days_column": ad, "tiers": [{"up_to": ondalık metin | null, "rate": ondalık metin}, ...], "chargeable_column": ad, "charge_column": ad, "decimals": 0–8 tam sayı}`; `free_days` ile `free_days_column`'dan tam olarak biri bulunur (ikisi birden ya da hiçbiri geçersiz; `null` değer verilmez, alan yazılmaz); diğer bütün alanlar zorunludur, başka alan yok. Her `tiers` öğesinde tam olarak `up_to` ve `rate` alanları bulunur.

## Birimler ve anlam

- Gün birimi her yerde aynıdır; kesirli gün serbesttir ve oransal ücretlenir. Kullanılan gün hücresi kullanıcı (ya da zincirdeki önceki adım, ör. date-diff-days) tarafından hesaplanmış değerdir; beceri tarih okumaz.
- Para birimi istekte belirtilmez; bedel ücretlerle aynı birimdedir.
- `up_to` kümülatif ücretli gün sınırıdır (serbest gün düşüldükten sonraki ücretli günler üzerinden), kademe uzunluğu değildir.

## Alan kuralları

- `tiers` 1–10 öğedir. Son öğenin `up_to` değeri `null`'dur; son öğe dışındaki her `up_to` ondalık metin ve > 0'dır, sayısal değerce kesin artandır (`5` ile `5.0` eşittir → geçersiz). Tek kademe `[{"up_to":null,"rate":"..."}]` biçimindedir. Son öğe dışında `null` ya da son öğede sayı geçersizdir.
- Her `rate` ondalık metin ve ≥ 0'dır; kademeler arasında artma ya da azalma şartı yoktur.
- `free_days` verilirse ondalık metin ve ≥ 0. `free_days_column` verilirse hücreleri ondalık metin ve ≥ 0.
- İstek düzeyindeki alanlar (`tiers`, `free_days`, `decimals`, sütun adları) satır olmasa da doğrulanır.
- Girdi sütunları (`id_column`, `days_column` ve verilmişse `free_days_column`) tabloda vardır ve birbirinden farklıdır. Yeni sütunlar (`chargeable_column`, `charge_column`) tabloda yoktur ve birbirinden farklıdır.
- Hücreler: kimlik hücresi boş olmayan metindir (`""` geçersiz; yalnız boşluktan oluşan değer geçerlidir ve aynen taşınır). Yinelenen kimlik serbesttir; satırlar birleştirilmez, her satır bağımsız hesaplanır. Kullanılan gün hücresi ondalık metin ve ≥ 0. Boş hücre (`""`) ondalık değildir → geçersiz.

## Hesap

- Ücretli gün: U = max(0, kullanılan − serbest), kesin.
- Bedel blok modeliyle, kesin (Fraction): s₀ = 0 ve sᵢ = `tiers[i].up_to` (son kademe için sınırsız) olmak üzere, bedel = Σᵢ rateᵢ × max(0, min(U, sᵢ) − sᵢ₋₁). Yani ücretli günlerin ilk s₁ günü rate₁, sonraki (s₂ − s₁) günü rate₂ ... ile ücretlenir; kesirli gün oransaldır.
- U bir sınıra tam eşitse üst kademe uygulanmaz (U = s₁ ise yalnız rate₁ × s₁; Örnek 1, C2).
- Yazım: `chargeable_column` kesin U'dur ve en kısa biçimde yazılır (sondaki kesir sıfırları ve boş kalan nokta atılır: `12.50` → `12.5`, `5.0` → `5`; 0 → `0`). `charge_column` kesin bedelden `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Negatif değer oluşmaz.
- Yazılacak bir değer 32 tam basamağı aşarsa (ondalık metin desenine sığmazsa) bütün girdi geçersizdir.

## Çıkış

- `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`. Sütunlar: girdi sütunları aynı sırada, ardından `chargeable_column`, `charge_column`. Satırlar girdi sırasıyla; girdi hücreleri birebir korunur.
- Satırsız tablo: iki yeni sütun adı eklenir, `rows` boş dizidir (istek alanları yine doğrulanır).

## Ortak kurallar

- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `+`, üs gösterimi, virgül, boşluk, `.5`, `5.` geçersiz; baştaki sıfırlar serbesttir, `007` = 7; `-0` sıfırdır ve çıkışta `-0` yazılmaz). JSON sayısı ondalık metin yerine geçmez (`"rate": 100` geçersiz).
- `decimals` JSON tam sayısıdır, 0–8 (`2.0`, `"2"`, `true` geçersiz).
- Sütun adları boş olmayan JSON metnidir ve birebir dizgi eşitliğiyle eşleşir: harf duyarlı, kırpma ve Unicode normalleştirme yok. Yalnız boşluktan oluşan ad (`" "`) geçerli bir addır, ancak tabloda birebir varsa bulunur.
- Ortak tablo: başlık boş olmayan, benzersiz adlardır; her satır başlık genişliğindedir; her hücre JSON metnidir. Adı geçmeyen sütunların içeriği denetlenmez ve aynen taşınır.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç verilmez.
- JSON'da yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur; bu beceriye gelmez.
- Belirlenimli: kayan nokta kullanılmaz; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Kapsam dışı

Demuraj ile detention (ekipmanın terminal dışında tutulması) ayrımı, hafta sonu ve resmî tatil günlerinin hariç tutulması, tarihlerden gün sayımı, zaman aşımı, KDV ve diğer vergiler, para birimi çevirisi, indirim ve sözleşme yorumu bu becerinin işi değildir. Beceri ücretin makul ya da hukuken geçerli olup olmadığına dair görüş vermez; yalnız verilen tarifeyle aritmetiği yapar.

## Örnekler (elle hesaplanmış)

Örnek 1 — istek düzeyinde serbest gün, kademe sınırında eşitlik.

Girdi:
```json
{"table":{"columns":["konteyner","gun"],"rows":[["C1","3"],["C2","9"],["C3","16.5"],["C4","4"]]},"id_column":"konteyner","days_column":"gun","free_days":"4","tiers":[{"up_to":"5","rate":"100"},{"up_to":"10","rate":"150"},{"up_to":null,"rate":"200"}],"chargeable_column":"ucretli_gun","charge_column":"bedel","decimals":2}
```

Hesap:
- C1: U = max(0, 3 − 4) = 0 → bedel 0 → `0`, `0.00`.
- C2: U = 9 − 4 = 5 = s₁ → yalnız 5 × 100 = 500; ikinci kademe uygulanmaz → `5`, `500.00`.
- C3: U = 16.5 − 4 = 12.5 → 5 × 100 + 5 × 150 + 2.5 × 200 = 500 + 750 + 500 = 1750 → `12.5`, `1750.00`.
- C4: U = 0 (kullanılan = serbest) → `0`, `0.00`.

Çıktı:
```json
{"ok":true,"result":{"table":{"columns":["konteyner","gun","ucretli_gun","bedel"],"rows":[["C1","3","0","0.00"],["C2","9","5","500.00"],["C3","16.5","12.5","1750.00"],["C4","4","0","0.00"]]}}}
```

Örnek 2 — satır başına serbest gün sütunu, `decimals` 0 ve `half_up`.

Girdi:
```json
{"table":{"columns":["id","kullanilan","serbest"],"rows":[["K1","7.25","2"],["K2","3","2"],["K3","1","2"]]},"id_column":"id","days_column":"kullanilan","free_days_column":"serbest","tiers":[{"up_to":"3","rate":"74.5"},{"up_to":null,"rate":"120.25"}],"chargeable_column":"U","charge_column":"B","decimals":0}
```

Hesap:
- K1: U = 5.25 → 3 × 74.5 + 2.25 × 120.25 = 223.5 + 270.5625 = 494.0625 → `5.25`, `494`.
- K2: U = 1 → 1 × 74.5 = 74.5 → `half_up` ile `75` (yarıda çifte yuvarlama 74 verirdi; kural `half_up`).
- K3: U = max(0, 1 − 2) = 0 → `0`, `0`.

Çıktı:
```json
{"ok":true,"result":{"table":{"columns":["id","kullanilan","serbest","U","B"],"rows":[["K1","7.25","2","5.25","494"],["K2","3","2","1","75"],["K3","1","2","0","0"]]}}}
```

Örnek 3 — geçersiz girdiler (her biri tek başına `INVALID_INPUT`, çıkış 2): `free_days` ve `free_days_column` birlikte ya da ikisi de yok; `free_days` `null`; `tiers` boş ya da 11 öğe; son öğenin `up_to` değeri `"20"`; ortadaki öğenin `up_to` değeri `null`; `up_to` dizisi `"5"`, `"5.0"` (kesin artan değil); ilk `up_to` `"0"`; `rate` `"-1"`; kullanılan gün hücresi `""` ya da `"-2"`; serbest gün hücresi `"x"`; `charge_column` tabloda zaten var; `chargeable_column` ile `charge_column` aynı ad; kimlik hücresi `""`; `decimals` `-1`.
