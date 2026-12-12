# size-ratio-cut-plan 0.1.0 sözleşmesi

Görev: beden başına sipariş adetleri, tek bir pastalın beden oranı ve azami kat sayısından kesim planını (toplam kat, pastal sayısı, son pastalın katı, beden başına kesilen ve fazla adet) çıkarır ve beden satırlarına sabit adlı yeni sütunlar olarak ekler. Kaynak: konfeksiyon kesim planlamasının temel tanımı (bir kat, pastal oranındaki her bedenden oran kadar parça verir; kat sayısı en çok kat gerektiren bedene göre seçilir; pastal katı serim üst sınırını aşamaz). Hesap özgündür, yalnız tam sayı aritmetiğidir.

Girdi: `{"table": ortak tablo, "size_column": ad, "quantity_column": ad, "ratio_column": ad, "max_plies": tam sayı}`; başka alan yok; üç sütun adı birbirinden farklıdır.

Kapsam: tek pastal oranı verilir; oran seçimi/eniyilemesi, birden çok pastal türü, kumaş metrajı (fabric-requirement adımı), fire ve renk/top dağılımı kapsam dışıdır.

## Girdi değerleri

- Bir satır = bir beden. Beden adı (`size_column` hücresi) boş olamaz ve yalnız boşluk karakterlerinden (Python `str.isspace()` doğru) oluşamaz; kırpma yapılmaz, karşılaştırma birebir dizgi eşitliğidir ve harf duyarlıdır (`M`, `m`, ` M` üç ayrı beden). Aynı beden adı iki satırda geçerse girdi geçersizdir (birleştirme yapılmaz).
- Sipariş adedi: ondalık metin, tam sayı değerli (`120.0` = 120, `120.5` geçersiz), ≥ 0.
- Pastal oranı: ondalık metin, tam sayı değerli, ≥ 0 (o bedenden bir katta çıkan parça sayısı; 0 = bu pastalda yok).
- Siparişi > 0 olan bir bedenin oranı 0 ise girdi geçersizdir (kesilemez).
- `max_plies`: JSON tam sayısı ≥ 1 (`60.0`, `"60"`, `true` geçersiz); satır olmasa da doğrulanır.

## Hesap (tam sayı, kesin)

- Toplam kat P = oranı > 0 olan bedenler üzerinde ⌈sipariş / oran⌉ değerlerinin en büyüğü; oranı > 0 beden yoksa ya da hepsinin siparişi 0 ise P = 0.
- Pastal sayısı L = ⌈P / max_plies⌉ (P = 0 ise 0). İlk L − 1 pastal `max_plies` katlıdır; son pastalın katı P − (L − 1) × max_plies (L = 1 ise P; L = 0 ise 0). Katlar pastallara dengelenerek dağıtılmaz.
- Beden başına kesilen = oran × P; fazla = kesilen − sipariş (her zaman ≥ 0; oranı 0 ve siparişi 0 olan bedende ikisi de 0).
- Bir sonuç 32 tam basamağı aşarsa girdi geçersizdir.

## Çıkış

- Girdi sütunları ve satır sırası aynen korunur; adı geçmeyen sütunlar denetlenmez ve hücreleri aynen taşınır. Sona sırasıyla sabit adlı beş sütun eklenir: `cut_quantity` (beden başına kesilen), `excess_quantity` (beden başına fazla), `total_plies` (P), `lay_count` (L), `last_lay_plies` (son pastalın katı). Son üçü plan değeridir ve her satırda aynıdır.
- Bütün yeni değerler ondalıksız tam sayı metnidir (`125`, `0`); nokta, işaret, baştaki sıfır yok.
- Satırsız tablo: yalnız beş sütun adı eklenir (`max_plies` yine doğrulanır).
- Beş sabit addan biri girdi tablosunda zaten varsa girdi geçersizdir.

## Örnekler (elle hesap)

Örnek 1:

```json
{"table": {"columns": ["size", "order", "ratio"],
           "rows": [["S", "120", "1"], ["M", "250", "2"], ["L", "230", "2"], ["XL", "90", "1"]]},
 "size_column": "size", "quantity_column": "order", "ratio_column": "ratio", "max_plies": 60}
```

⌈120/1⌉ = 120, ⌈250/2⌉ = 125, ⌈230/2⌉ = 115, ⌈90/1⌉ = 90 → P = 125. L = ⌈125/60⌉ = 3; son pastal 125 − 2 × 60 = 5 kat. Kesilen: 125, 250, 250, 125; fazla: 5, 0, 20, 35.

```json
{"table": {"columns": ["size", "order", "ratio", "cut_quantity", "excess_quantity", "total_plies", "lay_count", "last_lay_plies"],
           "rows": [["S", "120", "1", "125", "5", "125", "3", "5"],
                    ["M", "250", "2", "250", "0", "125", "3", "5"],
                    ["L", "230", "2", "250", "20", "125", "3", "5"],
                    ["XL", "90", "1", "125", "35", "125", "3", "5"]]}}
```

Örnek 2 (sıfır siparişli beden, tam katlı serim, `max_plies` 50): satırlar `["38", "0", "1"]`, `["40", "100", "2"]`, `["42", "50", "1"]`, `["44", "0", "0"]`. ⌈0/1⌉ = 0, ⌈100/2⌉ = 50, ⌈50/1⌉ = 50; 44'ün oranı 0 (siparişi 0, geçerli, hesaba girmez) → P = 50. L = 1; son pastal 50. Kesilen: 50, 100, 50, 0; fazla: 50, 0, 0, 0. Çıkış satırları `["38", "0", "1", "50", "50", "50", "1", "50"]`, `["40", "100", "2", "100", "0", "50", "1", "50"]`, `["42", "50", "1", "50", "0", "50", "1", "50"]`, `["44", "0", "0", "0", "0", "50", "1", "50"]`.

Örnek 3 (bütün siparişler 0): satırlar `["S", "0", "1"]`, `max_plies` 10 → P = 0, L = 0, son pastal 0; satır `["S", "0", "1", "0", "0", "0", "0", "0"]`.

## Geçersizlik ve ortak kurallar

- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Boş hücre (`""`) ya da boşluk içeren hücre sayı sütunlarında desene uymaz, geçersizdir.
- Her satır başlık genişliğindedir; sütun adları boş değil ve benzersizdir; adı geçen sütunlar tabloda vardır.
- Kurala uymayan tek bir hücre (adı geçen sütunlarda) bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: yalnız tam sayı aritmetiği; aynı girdi her ortamda bayt bayt aynı çıktıyı verir.
