# cdr-billing-rounding 0.1.0 sözleşmesi

Görev: her satırda görüşme süresini ilk dilim ve artım kuralıyla ücretlenen saniyeye yuvarlar, dakika ücretiyle çarpıp ücreti bulur ve iki yeni sütun olarak en sona ekler. Kaynak: telekom tarifelendirmesinde yaygın "ilk dilim/artım" gösterimi (ör. 60/60, 30/6, 1/1); bir dış standardın tablosuna ya da koduna dayanmaz, kural bu sözleşmede kesin olarak tanımlanır (özgün tanım).

Girdi: `{"table": ortak tablo, "duration_column": ad, "rate_column": ad, "first_interval": tam sayı, "increment": tam sayı, "decimals": 0–8 tam sayı, "billed_seconds_column": ad, "charge_column": ad}`; bütün alanlar zorunlu; başka alan yok.

- Zincir: önceki adım `csv-table-read`, sonraki `table-group-sum` (ör. abone başına toplam) ve `table-xlsx-write`. Beceri yalnız bu yuvarlama ve ücretlendirme adımını yapar.
- Kapsam dışı: bağlantı (kurulum) ücreti, gün içi/hafta sonu tarifesi, paket dakikası, indirim, vergi, para birimi dönüşümü. Çıktı fatura ya da tarife taahhüdü değildir; yalnız verilen kurala göre hesaptır.
- `duration_column` ve `rate_column` birbirinden farklıdır. `billed_seconds_column` ve `charge_column` birbirinden farklıdır ve tabloda yoktur.
- İstekteki her ad (dört sütun adı) boş olmayan ve en az bir boşluk dışı karakter içeren dizgidir (bütün karakterleri Python `str.isspace()` anlamında boşluk olan ad geçersizdir). Adlar kırpılmaz; karşılaştırma birebir ve harf duyarlıdır (`Duration` ≠ `duration`).
- `first_interval` (ilk dilim, saniye) ve `increment` (artım, saniye) JSON tam sayısıdır, 1 ≤ değer ≤ 3600 (`60.0`, `"60"`, `true` geçersiz). `decimals` JSON tam sayısıdır, 0–8. Üçü de satır olmasa da doğrulanır.
- Süre hücresi (saniye): yalnız ASCII rakamlardan oluşan, baştaki sıfırı olmayan tam sayı metni (`^(0|[1-9][0-9]{0,31})$`). Ondalık yazım (`60.0`, `12.5`), baştaki sıfır (`007`), işaret (`+5`, `-0`), boşluk ya da boş hücre geçersizdir. Gerekçe: CDR süresi tam saniyedir; baştaki sıfır sütunun sayı değil kod olarak okunduğunu gösterebilir, sessizce düzeltilmez.
- Dakika ücreti hücresi: ondalık metin, değer ≥ 0 (`-0` sıfırdır ve kabul edilir). Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç).
- Ücretlenen saniye b, süre s, ilk dilim F, artım I için: s = 0 ise b = 0 (cevapsız ya da kurulmamış arama ücretlenmez); 0 < s ≤ F ise b = F; s > F ise b = F + ⌈(s − F) / I⌉ × I. Tam sayı aritmetiğiyle kesin hesaplanır.
- Ücret = b / 60 × dakika ücreti, kesin kesirle (Fraction ya da yeterli duyarlıklı Decimal; kayan nokta yok) hesaplanır, `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `0.125`→`0.13`) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Negatif sıfır yazılmaz (`0.00`).
- `billed_seconds_column` hücresi b'nin baştaki sıfırsız tam sayı metnidir (`0`, `30`, `120`).
- Sonuç sınırı: b ya da yuvarlanmış ücret 32 tam basamağı aşarsa (ondalık metin desenine sığmazsa) girdi geçersizdir.
- Çıkış: girdi tablosunun bütün sütunları ve satırları aynı sırayla, değişmeden; en sona önce `billed_seconds_column`, sonra `charge_column` eklenir. Satır sırası değişmez; satırlar birbirinden bağımsızdır, yinelenen satır ya da aynı arama kimliği birleştirilmez, her satır ayrı hesaplanır.
- Adı geçmeyen sütunların hücreleri denetlenmez ve aynen kopyalanır (tablo kuralı gereği yine JSON dizgisi olmalıdır). Tablo başlığında yalnız boşluklu ad bulunması, istekte geçmedikçe sorun değildir.
- Satırsız tablo: yalnız iki sütun adı eklenir, `rows` boş kalır.
- Her satır başlık genişliğindedir; sütun adları boş değil ve benzersizdir; her hücre JSON dizgisidir; adı geçen girdi sütunları tabloda vardır.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. Yinelenen JSON anahtarı standart gereği `INVALID_JSON` olur.
- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0. Belirlenimli: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

Örnek 1 (30/6 kuralı, ücret 0.25/dk, `decimals` 2):

Girdi:
`{"table":{"columns":["call_id","duration_s","rate_per_min"],"rows":[["AB-12","0","0.25"],["BZ-14","12","0.25"],["HT-21","30","0.25"],["KM-30","42","0.25"],["CD-31","43","0.25"]]},"duration_column":"duration_s","rate_column":"rate_per_min","first_interval":30,"increment":6,"decimals":2,"billed_seconds_column":"billed_s","charge_column":"charge"}`

Elle hesap:
- AB-12: s = 0 → b = 0; ücret 0 → `0.00` (sıfır süre).
- BZ-14: 0 < 12 ≤ 30 → b = 30; 30/60 × 0.25 = 0.125 → `half_up` → `0.13` (ilk dilimden kısa; yarıya denk gelen yuvarlama, `half_even` olsaydı `0.12` olurdu).
- HT-21: s = 30 = F → b = 30; ücret `0.13` (ilk dilime tam eşit).
- KM-30: s − F = 12, ⌈12/6⌉ = 2 → b = 30 + 12 = 42; 42/60 × 0.25 = 0.175 → `0.18` (artıma tam bölünen fazla).
- CD-31: s − F = 13, ⌈13/6⌉ = 3 → b = 30 + 18 = 48; 48/60 × 0.25 = 0.2 → `0.20` (artıma bölünmeyen fazla).

Çıktı:
`{"ok":true,"result":{"table":{"columns":["call_id","duration_s","rate_per_min","billed_s","charge"],"rows":[["AB-12","0","0.25","0","0.00"],["BZ-14","12","0.25","30","0.13"],["HT-21","30","0.25","30","0.13"],["KM-30","42","0.25","42","0.18"],["CD-31","43","0.25","48","0.20"]]}}}`

Örnek 2 (60/60 kuralı, ücret 1.20/dk, `decimals` 2):

Girdi:
`{"table":{"columns":["call_id","duration_s","rate_per_min"],"rows":[["AB-12","60","1.20"],["BZ-14","61","1.20"]]},"duration_column":"duration_s","rate_column":"rate_per_min","first_interval":60,"increment":60,"decimals":2,"billed_seconds_column":"billed_s","charge_column":"charge"}`

Elle hesap: AB-12: 60 = F → b = 60; 60/60 × 1.20 = 1.2 → `1.20`. BZ-14: ⌈1/60⌉ = 1 → b = 120; 120/60 × 1.20 = 2.4 → `2.40`.

Çıktı:
`{"ok":true,"result":{"table":{"columns":["call_id","duration_s","rate_per_min","billed_s","charge"],"rows":[["AB-12","60","1.20","60","1.20"],["BZ-14","61","1.20","120","2.40"]]}}}`

Örnek 3 (geçersiz): Örnek 2 girdisinde BZ-14 süresi `"61.0"` ya da `"061"` ise, ya da `increment` `0` ise → `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

Örnek 4 (satırsız): `{"table":{"columns":["call_id","duration_s","rate_per_min"],"rows":[]},"duration_column":"duration_s","rate_column":"rate_per_min","first_interval":60,"increment":60,"decimals":2,"billed_seconds_column":"billed_s","charge_column":"charge"}` → `{"ok":true,"result":{"table":{"columns":["call_id","duration_s","rate_per_min","billed_s","charge"],"rows":[]}}}`.
