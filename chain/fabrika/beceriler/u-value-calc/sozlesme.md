# u-value-calc 0.1.0 sözleşmesi

Görev: her satırı bir yapı katmanı olan tablodan, grup (yapı elemanı) başına toplam ısıl direnci R_toplam = Rsi + Σ d/λ + Rse ve ısıl geçirgenliği U = 1/R_toplam hesaplar ve grup başına bir satırlık yeni tablo çıkarır. Kaynak: genel yapı fiziği tanımı (düzlemsel, homojen katmanların seri ısıl dirençleri toplanır: katman direnci R = d/λ; iç ve dış yüzey ısıl direnci Rsi ve Rse eklenir; U toplam direncin tersidir). Belirli bir standardın metni ya da tablosu kopyalanmamıştır; ISO 6946 telifli olduğundan yüzey dirençleri ve düzeltme terimleri buradan alınmaz. Rsi ve Rse istekte verilir, gömülü varsayılan yoktur. Kod alınmamıştır; yalnız tanım ve formül.

**Doğruluk sınırı:** sonuç yalnız verilen kalınlık, iletkenlik ve yüzey dirençleri kadar doğrudur. Beceri ısı köprülerini, homojen olmayan (paralel yollu) katmanları, hava boşluklarının dirençlerini (gerekirse kullanıcı eşdeğer d ve λ ile ayrı katman olarak verir), mekanik bağlantı ve yağmur etkisi düzeltmelerini, nemi ya da yüzey direncinin ısı akış yönüne göre seçimini modellemez; Rsi/Rse seçimi kullanıcının kararıdır ve aynı çağrıdaki bütün gruplara aynı değerler uygulanır (farklı yüzey dirençli elemanlar ayrı çağrıyla hesaplanır).

Birimler: d m, λ W/(m·K), Rsi, Rse ve R_toplam m²·K/W, U W/(m²·K). Birim dönüşümü yoktur (kalınlık mm verilirse sonuç yanlış olur; beceri bunu fark edemez).

Zincirdeki yeri (uygulama 015-07): `csv-table-read` → `u-value-calc` → `table-column-multiply` (U × alan) → `table-column-multiply` (× sıcaklık farkı) → `table-xlsx-write`. Isı kaybı Φ = U·A·ΔT bu becerinin işi değildir; bu adımı mümkün kılmak için alan ve sıcaklık farkı gibi eleman başına değerler `carry_columns` ile çıkış tablosuna taşınır (aşağıya bakınız). Taşınan değerler denetlenmeden aynen yazılır; çarpma becerisi onları kendi kuralıyla denetler. Sonraki çarpmalar yuvarlanmış `u_value` metnini kullanır; yuvarlama kaybını azaltmak için yeterli `decimals` (en çok 8) seçmek kullanıcının işidir.

Girdi: `{"table": ortak tablo, "group_column": ad, "thickness_column": ad, "conductivity_column": ad, "rsi": ondalık metin, "rse": ondalık metin, "carry_columns": [ad, ...], "decimals": 0–8 tam sayı}`; `carry_columns` isteğe bağlıdır (yoksa `[]` sayılır), diğer yedi alan zorunludur; başka alan yok. `null` hiçbir alanda geçerli değildir.

## Parametreler

- `group_column`, `thickness_column`, `conductivity_column` boş olmayan JSON metinleridir, birbirinden farklıdır ve tabloda vardır.
- `rsi` ve `rse` JSON metnidir (JSON sayısı `0.13` geçersiz), ondalık metin desenine uyar ve ≥ 0'dır (`0` geçerlidir, ör. yüzey direnci ihmal edilen hesap); satır olmasa da doğrulanır.
- `carry_columns`: JSON dizisi (boş olabilir); her öğe boş olmayan JSON metnidir, tabloda vardır, öğeler birbirinden farklıdır ve hiçbiri `group_column`, `thickness_column` ya da `conductivity_column` değildir. Sırası çıkış sütun sırasını belirler.
- `decimals` JSON tam sayısıdır, 0 ≤ değer ≤ 8 (`2.0`, `"2"`, `true`, `9`, `-1` geçersiz); satır olmasa da doğrulanır. `r_total` ve `u_value` ikisi de bu basamakla yazılır.
- Çıkış sütun adları sabittir: `r_total`, `u_value`. `group_column` ya da `carry_columns` öğelerinden biri bu iki addan biriyse girdi geçersizdir (çıkış sütunları birbirinden farklı olmalıdır). Çıkış yeni tablodur: bu adların girdi tablosunda başka bir sütun olarak bulunması (ve taşınmaması) sorun değildir.

## Geçerlilik kuralları

- Grup anahtarı: `group_column` hücresi; boş olmayan metin (`""` geçersiz). Yalnız boşluktan oluşan anahtar (`" "`) geçerlidir. Eşitlik birebir dizgi eşitliğidir: kırpma yok, harf duyarlı (`Duvar` ile `DUVAR` iki ayrı gruptur; `DUVAR ` ile `DUVAR` de ayrıdır).
- d: `thickness_column` hücresi, ondalık metin, d > 0.
- λ: `conductivity_column` hücresi, ondalık metin, λ > 0.
- Taşınan sütunlar: her `carry_columns` sütununda, bir grubun bütün satırlarındaki hücreler birebir aynı dizgi olmalıdır (`120` ile `120.0` farklıdır → geçersiz). Bu hücreler başka hiçbir biçimde denetlenmez (boş ya da sayı olmayan olabilir).
- Yinelenen anahtar: aynı grup anahtarı tablonun herhangi bir yerinde (art arda olması gerekmez) birden çok satırda gelebilir; bu, o elemanın katmanlarıdır ve hepsi toplanır. Aynı katmanın yanlışlıkla iki kez yazılması fark edilmez ve iki kez toplanır. Katman sırası sonucu etkilemez.

## Hesap

Grup başına, kesin kesirle (Fraction ya da hiçbir ara adımı yuvarlamayan eşdeğeri; kayan nokta yok):

- R_toplam = Rsi + Σ (d / λ) + Rse (Σ grubun bütün satırları üzerinden). Grupta en az bir satır ve d > 0 olduğundan R_toplam > 0'dır.
- U = 1 / R_toplam, **yuvarlanmamış kesin R_toplam'dan**; yuvarlanmış R'den türetilmez.
- `r_total` ve `u_value` `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa: `1.25`, 1 basamak → `1.3`) birer kez yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Değerler > 0'dır; sıfıra yuvarlanırsa işaretsiz yazılır (`0.000`).
- Yuvarlanmış `r_total` ya da `u_value`'nun tam kısmı 32 basamağı aşarsa bütün girdi geçersizdir.

## Çıkış

- Başarı: `{"ok":true,"result":{"table": çıkış tablosu}}`, çıkış 0.
- Sütunlar: `group_column`, ardından `carry_columns` verilen sırayla, ardından `r_total`, `u_value`. Adı geçmeyen sütunlar (ör. katman adı) çıkışa alınmaz.
- Satırlar: grup başına bir satır, gruplar tabloda ilk görüldükleri sırayla. Grup anahtarı ve taşınan hücreler girdideki dizgiyle aynen yazılır.
- Satırsız tablo: yukarıdaki sütunlarla satırsız sonuç (parametreler yine doğrulanır; adı geçen sütunlar tabloda olmalıdır).

## Ortak kurallar

- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre, `+0.2`, `.2`, `0.`, `0,2`, `2e-1`, `200mm` geçersizdir; bu kural `thickness_column`, `conductivity_column`, `rsi` ve `rse` içindir.
- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir. Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı; yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir.
- Adı geçmeyen sütunların hücreleri denetlenmez.
- Yinelenen JSON anahtarı §5.2 gereği `INVALID_JSON`'dur; yinelenen sütun adı geçersizdir.
- Adı geçen sütunlarda kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: gömülü veri ve kayan nokta yoktur; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örnek 1 (iki eleman, satırları karışık; alan ve sıcaklık farkı taşınır; Rsi 0.13, Rse 0.04; `decimals` 3; bu değerler örnektir, varsayılan değildir):

Girdi:
`{"table":{"columns":["eleman","katman","d","lambda","alan","dT"],"rows":[["DUVAR","ic siva","0.02","0.5","120","20"],["DUVAR","tugla","0.19","0.38","120","20"],["CATI","yalitim","0.12","0.035","80.5","20"],["DUVAR","yalitim","0.05","0.04","120","20"],["CATI","beton","0.2","2","80.5","20"],["DUVAR","dis siva","0.02","1","120","20"]]},"group_column":"eleman","thickness_column":"d","conductivity_column":"lambda","rsi":"0.13","rse":"0.04","carry_columns":["alan","dT"],"decimals":3}`

Hesap:
- DUVAR: 0.02/0.5 = 0.04; 0.19/0.38 = 0.5; 0.05/0.04 = 1.25; 0.02/1 = 0.02; Σ = 1.81; R = 0.13 + 1.81 + 0.04 = 1.98 → `1.980`; U = 1/1.98 = 0.50505… → `0.505`.
- CATI: 0.12/0.035 = 3.4285714…; 0.2/2 = 0.1; R = 0.13 + 3.5285714… + 0.04 = 3.6985714… (= 2589/700) → `3.699`; U = 700/2589 = 0.270374… → `0.270`.

Çıktı:
`{"ok":true,"result":{"table":{"columns":["eleman","alan","dT","r_total","u_value"],"rows":[["DUVAR","120","20","1.980","0.505"],["CATI","80.5","20","3.699","0.270"]]}}}`, çıkış 0.

Zincir devamı (bu becerinin çıktısı değildir; yalnız biçimin amacını gösterir): `table-column-multiply` ile `u_value` × `alan` ve ardından × `dT`, DUVAR için 0.505 × 120 × 20 = 1212 W verir.

Örnek 2 (taşınan sütun yok; `decimals` 1; tam yarı ve U'nun kesin R'den hesaplanması):

Girdi:
`{"table":{"columns":["grup","d","lambda"],"rows":[["A","0.126","0.2"],["B","0.0679","0.1"]]},"group_column":"grup","thickness_column":"d","conductivity_column":"lambda","rsi":"0.13","rse":"0.04","decimals":1}`

Hesap:
- A: 0.126/0.2 = 0.63; R = 0.13 + 0.63 + 0.04 = 0.8 → `0.8`; U = 1/0.8 = 1.25, tam yarı → `1.3` (yarımda çift kuralı `1.2` verirdi; bu yanlıştır).
- B: 0.0679/0.1 = 0.679; R = 0.849 → `0.8`; U = 1/0.849 = 1.17785… → `1.2` (yuvarlanmış R = 0.8'den hesaplansaydı `1.3` olurdu; bu yanlıştır).

Çıktı:
`{"ok":true,"result":{"table":{"columns":["grup","r_total","u_value"],"rows":[["A","0.8","1.3"],["B","0.8","1.2"]]}}}`, çıkış 0.

Örnek 3 (satırsız): Örnek 1'de `"rows":[]` → `{"ok":true,"result":{"table":{"columns":["eleman","alan","dT","r_total","u_value"],"rows":[]}}}`, çıkış 0.

Örnek 4 (geçersiz; her biri `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2). Örnek 1'den tek değişiklikle:
- Bir `d` hücresi `"0"`, `"-0.02"`, `""` ya da `"20mm"`; bir `lambda` hücresi `"0"`; bir `eleman` hücresi `""`.
- İkinci DUVAR satırında `alan` `"120.0"` (grup içinde taşınan değer farklı).
- `"rsi":"-0.13"`, `"rse":0.04` (JSON sayısı); `rsi` alanı yok.
- `"carry_columns":["alan","alan"]`; `"carry_columns":["d"]` (hesap sütunu); `"carry_columns":["yok"]`; `"carry_columns":"alan"` (dizi değil); `"group_column":"lambda"` (iletkenlik sütunuyla aynı); `"decimals":9`.
- Tabloda `r_total` adlı bir sütun varken `"carry_columns":["r_total"]`.
