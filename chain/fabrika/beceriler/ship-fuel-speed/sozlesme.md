# ship-fuel-speed 0.1.0 sözleşmesi

Görev: her satırda (bir gemi ya da bacak) referans günlük tüketimi seyir hızının referans hıza oranının verilen üssüyle ölçekleyerek günlük yakıt tüketimini ve, mesafe verilirse, seyir gününü ve sefer tüketimini hesaplar ve yeni sütunlar olarak en sona ekler. Kaynak: gemi direnci ve pervane yasasından gelen genel yaklaşım (sevk gücü, dolayısıyla günlük yakıt tüketimi, hızın yaklaşık kübüyle değişir: "kübik kural"); denizcilik mühendisliği ders kitaplarında genel olarak verilen kamu bilgisidir ve burada kendi sözlerimizle tanımlanır, ticari yazılım ya da yayından metin veya tablo alınmaz.

Girdi: `{"table": ortak tablo, "ref_consumption_column": ad, "ref_speed_column": ad, "speed_column": ad, "distance_column": ad, "exponent": 2–4 tam sayı, "daily_column": ad, "days_column": ad, "voyage_column": ad, "decimals": 0–8 tam sayı}`; `distance_column`, `days_column` ve `voyage_column` birlikte ya hepsi bulunur ya hiçbiri bulunmaz (yalnız biri ya da ikisi geçersiz; `null` değer verilmez, alan yazılmaz); diğer alanlar zorunludur, başka alan yok.

## Birimler ve anlam

- Referans tüketim ton/gün, hızlar knot (deniz mili/saat), mesafe deniz milidir. Günlük tüketim ton/gün, seyir günü gün, sefer tüketimi tondur.
- Bu yaklaşık bir kuraldır: hava ve deniz durumu, akıntı, draft ve trim, gövde ve pervane kirliliği, makine verimi değişimi ve yardımcı makine/kazan tüketimini içermez; referans noktasından uzaklaştıkça sapma artar. Beceri bu etkileri modellemez ve sonucun gerçek tüketime uygunluğu hakkında görüş vermez.

## Alan kuralları

- `exponent` JSON tam sayısıdır, 2 ≤ üs ≤ 4 (`3.0`, `"3"`, `true` geçersiz); satır olmasa da doğrulanır (`decimals` ve sütun adları da).
- Girdi sütunları (`ref_consumption_column`, `ref_speed_column`, `speed_column` ve verilmişse `distance_column`) tabloda vardır ve birbirinden farklıdır. Yeni sütunlar (`daily_column` ve verilmişse `days_column`, `voyage_column`) tabloda yoktur ve birbirinden farklıdır.
- Hücreler: referans tüketim, referans hız ve seyir hızı ondalık metin ve > 0. Mesafe ondalık metin ve ≥ 0 (0 mesafe → 0 gün, 0 sefer tüketimi). Boş hücre (`""`) ondalık değildir → geçersiz.

## Hesap

Bütün hesap kesindir (Fraction); ara yuvarlama yoktur.
- Günlük tüketim D = ref_tüketim × (hız / ref_hız)^üs.
- Seyir günü T = mesafe / (hız × 24).
- Sefer tüketimi V = D × T, kesin D ve kesin T ile; yazılmış (yuvarlanmış) D ve T çarpılmaz (Örnek 1, G1).
- Yazım: D, T ve V kesin değerlerden `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Negatif değer oluşmaz.
- Yazılacak bir değer 32 tam basamağı aşarsa (ondalık metin desenine sığmazsa) bütün girdi geçersizdir.

## Çıkış

- `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`. Sütunlar: girdi sütunları aynı sırada, ardından `daily_column`; mesafe verilmişse ardından `days_column`, `voyage_column`. Satırlar girdi sırasıyla; girdi hücreleri birebir korunur.
- Satırsız tablo: yeni sütun adları eklenir, `rows` boş dizidir (istek alanları yine doğrulanır).

## Ortak kurallar

- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `+`, üs gösterimi, virgül, boşluk, `.5`, `5.` geçersiz; baştaki sıfırlar serbesttir, `007` = 7; `-0` sıfırdır ve çıkışta `-0` yazılmaz).
- `decimals` JSON tam sayısıdır, 0–8 (`2.0`, `"2"`, `true` geçersiz).
- Sütun adları boş olmayan JSON metnidir ve birebir dizgi eşitliğiyle eşleşir: harf duyarlı, kırpma ve Unicode normalleştirme yok. Yalnız boşluktan oluşan ad (`" "`) geçerli bir addır, ancak tabloda birebir varsa bulunur.
- Ortak tablo: başlık boş olmayan, benzersiz adlardır; her satır başlık genişliğindedir; her hücre JSON metnidir. Adı geçmeyen sütunların içeriği denetlenmez ve aynen taşınır (gemi adı gibi kimlik sütunları istekte yer almaz ve denetlenmez; yinelenen değerler serbesttir, satırlar birleştirilmez).
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç verilmez.
- JSON'da yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur; bu beceriye gelmez.
- Belirlenimli: kayan nokta kullanılmaz; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Kapsam dışı

Hava, akıntı, draft, gövde kirliliği ve yardımcı makine tüketimi düzeltmeleri, ekonomik hız optimizasyonu, yakıt türüne göre ayrım, CO2 hesabı, varış zamanı tahmini ve mesafe hesabı bu becerinin işi değildir; mesafe zincirde önceki adımdan (ör. great-circle-distance) ya da kullanıcıdan gelir.

## Örnekler (elle hesaplanmış)

Örnek 1 — kübik kural, mesafeli, `decimals` 2.

Girdi:
```json
{"table":{"columns":["gemi","ref_tpd","ref_kn","kn","nm"],"rows":[["G1","40","14","12","3000"],["G2","30","15","15","0"]]},"ref_consumption_column":"ref_tpd","ref_speed_column":"ref_kn","speed_column":"kn","distance_column":"nm","exponent":3,"daily_column":"gunluk_t","days_column":"seyir_gun","voyage_column":"sefer_t","decimals":2}
```

Hesap:
- G1: D = 40 × (12/14)³ = 40 × 1728/2744 = 8640/343 = 25.18950… → `25.19`. T = 3000 / (12 × 24) = 125/12 = 10.41666… → `10.42`. V = 8640/343 × 125/12 = 90000/343 = 262.39067… → `262.39`. (Yazılmış değerlerin çarpımı 25.19 × 10.42 = 262.4798 → `262.48` olurdu; kural kesin değerleri çarpar.)
- G2: hız = referans hız → D = 30 → `30.00`; mesafe 0 → T = 0 → `0.00`, V = 0 → `0.00`.

Çıktı:
```json
{"ok":true,"result":{"table":{"columns":["gemi","ref_tpd","ref_kn","kn","nm","gunluk_t","seyir_gun","sefer_t"],"rows":[["G1","40","14","12","3000","25.19","10.42","262.39"],["G2","30","15","15","0","30.00","0.00","0.00"]]}}}
```

Örnek 2 — mesafesiz, yalnız günlük tüketim, `decimals` 3 ve `half_up`.

Girdi:
```json
{"table":{"columns":["bacak","r","v0","v"],"rows":[["B1","20","10","12.5"]]},"ref_consumption_column":"r","ref_speed_column":"v0","speed_column":"v","exponent":3,"daily_column":"tpd","decimals":3}
```

Hesap: D = 20 × (12.5/10)³ = 20 × 1.953125 = 39.0625 → `half_up` ile `39.063` (yarıda çifte yuvarlama 39.062 verirdi).

Çıktı:
```json
{"ok":true,"result":{"table":{"columns":["bacak","r","v0","v","tpd"],"rows":[["B1","20","10","12.5","39.063"]]}}}
```

Örnek 3 — geçersiz girdiler (her biri tek başına `INVALID_INPUT`, çıkış 2): `distance_column` var, `days_column` ya da `voyage_column` yok; `days_column` var, `distance_column` yok; `distance_column` `null`; `exponent` 1, 5, `3.0` ya da `"3"`; hız, referans hız ya da referans tüketim hücresi `"0"`; mesafe hücresi `"-1"` ya da `""`; `daily_column` tabloda zaten var; `days_column` ile `voyage_column` aynı ad; `speed_column` ile `ref_speed_column` aynı ad; `decimals` 9.
