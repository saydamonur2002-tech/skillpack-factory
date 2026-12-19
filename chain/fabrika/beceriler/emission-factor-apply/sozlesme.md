# emission-factor-apply 0.1.0 sözleşmesi

Görev: her satırda faaliyet miktarını, satırın faktör anahtarına ait gaz başına emisyon faktörleriyle çarparak gaz başına emisyonu (ve GWP tablosu verilmişse CO2e'yi) yeni sütunlar olarak en sona ekler. Kaynak: GHG Protocol hesap yönteminin genel tanımı, emisyon = faaliyet verisi × emisyon faktörü, CO2e = Σ (gaz emisyonu × GWP); CO2e bağıntısının kamu malı eşdeğeri ABD 40 CFR Part 98 Subpart A, Denklem A-1'dir (CO2e = Σ GHGi × GWPi). Metin ya da tablo kopyalanmaz; hiçbir faktör ya da GWP değeri beceriye gömülü değildir, hepsi istekten gelir.

Girdi: `{"table": ortak tablo, "activity_column": ad, "key_column": ad, "gases": [gaz adı, ...], "factors": {anahtar: {gaz adı: ondalık metin, ...}, ...}, "gwp": {gaz adı: ondalık metin, ...}, "decimals": 0–8 tam sayı}`; `gwp` isteğe bağlıdır, diğerleri zorunludur; başka alan yok; `activity_column` ile `key_column` farklıdır.

- Bir satır = bir faaliyet kaydı. `activity_column` faaliyet miktarıdır (yakıt miktarı, kWh, km, ton …); hücre ondalık metin ve ≥ 0. `key_column` faktör anahtarıdır (ör. yakıt türü).
- Birim: her faktör "kg gaz / faaliyet birimi" kabul edilir ve sonuç kg gazdır; beceri birim denetlemez, faaliyet biriminin faktörle uyumu kullanıcının sorumluluğundadır (gerekirse önce `unit-convert`). GWP birimsizdir; CO2e sonucu kg CO2e'dir.
- `gases`: en az 1 öğe; her öğe `^[A-Za-z0-9][A-Za-z0-9._-]{0,31}$` desenine uyan gaz adı; öğeler birebir dizgi eşitliğiyle birbirinden farklı (harf duyarlı: `CO2` ile `co2` iki ayrı gazdır).
- `factors`: en az 1 anahtar. Her anahtar boş olmayan metindir ve yalnız boşluk karakterlerinden oluşamaz (Python `str.isspace()` doğru ise geçersiz); baştaki/sondaki boşluk kırpılmaz, anahtarın parçasıdır. Her anahtarın değeri, anahtar kümesi `gases` kümesine tam eşit bir nesnedir (eksik gaz geçersizdir, sessizce 0 sayılmaz; `gases`'ta olmayan fazladan gaz da geçersizdir). Faktör değerleri ondalık metin ve ≥ 0; bir gazın katkısı yoksa açıkça `"0"` yazılır.
- `gwp` (verilmişse): anahtar kümesi `gases` kümesine tam eşit; değerler ondalık metin ve > 0.
- Eşleme: satırın `key_column` hücresi `factors` anahtarlarından biriyle birebir dizgi eşitliğiyle eşleşmelidir (harf duyarlı, kırpma yok, Unicode normalleştirme yok: `Diesel` ≠ `diesel` ≠ `diesel `). Eşleşmeyen anahtar, boş hücre (`""`) ya da yalnız boşluklu hücre geçersiz girdidir; hiçbir durumda 0 yazılmaz. Aynı anahtar birçok satırda geçebilir. Hiçbir satırın kullanmadığı `factors` anahtarları da tam olarak doğrulanır.
- JSON nesnesinde yinelenen anahtar (ör. `factors` içinde aynı yakıt iki kez ya da bir yakıtın nesnesinde aynı gaz iki kez) standart §5.2 gereği `INVALID_JSON` ("Girdi geçerli JSON değil."), çıkış 2'dir.
- Hesap: g gazı için emisyon = faaliyet × `factors[anahtar][g]`, kesin (Decimal/Fraction, kayan nokta yok). `gwp` verilmişse CO2e = Σg (faaliyet × faktör_g × `gwp[g]`), yuvarlanmamış kesin gaz emisyonlarından hesaplanır (yuvarlanmış gaz sütunlarından değil).
- Yazım: her sonuç `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `1.25`, `decimals` 1 → `1.3`) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz; 0 sonuç `decimals` 3 ile `0.000`). Değerler negatif olamadığından sonuç negatif olmaz; `-0` yazılmaz.
- Yuvarlanmış bir sonucun tam kısmı 32 basamağı aşarsa (ondalık metin desenine sığmazsa) bütün girdi geçersizdir.
- Çıkış sütunları: girdi tablosunun bütün sütunları aynı sırada ve değişmeden; ardından `gases` sırasıyla her gaz için `<gaz>_kg` (ör. `CO2_kg`, `CH4_kg`); `gwp` verilmişse en sona `co2e_kg`. Satırlar girdi sırasıyla, satır sayısı aynı. Yeni sütun adları tabloda bulunmamalı ve birbirinden farklı olmalıdır (ör. `gwp` verilmişken `co2e` adlı gaz `co2e_kg` çakışması verir → geçersiz).
- `decimals` JSON tam sayısıdır (`2.0`, `"2"`, `true` geçersiz). `gases`, `factors`, `gwp` ve `decimals` satır olmasa da doğrulanır. Satırsız tablo: yalnız yeni sütun adları eklenir, satırsız sonuç.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve ≥ 0 koşulunu sağlar; çıkışta `-0` yazılmaz). Boş hücre ondalık metin değildir.
- Her satır başlık genişliğindedir; hücreler JSON metinleridir (ortak tablo); adı geçen iki sütun tabloda vardır. Adı geçmeyen sütunların içeriği denetlenmez ve aynen kopyalanır.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar.
- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[[...],...]}}}`.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

Örnek 1 (elle hesaplı). Faktör ve GWP değerleri uydurmadır, yalnız hesap gösterimi içindir; IPCC/DEFRA/EPA değeri değildir.

Girdi: `{"table":{"columns":["site","fuel","qty"],"rows":[["A","diesel","100"],["B","natural_gas","250.5"],["A","diesel","0"]]},"activity_column":"qty","key_column":"fuel","gases":["CO2","CH4"],"factors":{"diesel":{"CO2":"2.68","CH4":"0.0001"},"natural_gas":{"CO2":"2.02","CH4":"0.00004"}},"gwp":{"CO2":"1","CH4":"28"},"decimals":3}`

- Satır 1: CO2 = 100 × 2.68 = 268 → `268.000`; CH4 = 100 × 0.0001 = 0.01 → `0.010`; CO2e = 268 × 1 + 0.01 × 28 = 268.28 → `268.280`.
- Satır 2: CO2 = 250.5 × 2.02 = 506.01 → `506.010`; CH4 = 250.5 × 0.00004 = 0.01002 → `0.010`; CO2e = 506.01 + 0.01002 × 28 = 506.29056 → `506.291` (yuvarlanmış sütunlardan hesaplansaydı 506.290 çıkardı; bu yanlıştır).
- Satır 3: hepsi 0 → `0.000`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["site","fuel","qty","CO2_kg","CH4_kg","co2e_kg"],"rows":[["A","diesel","100","268.000","0.010","268.280"],["B","natural_gas","250.5","506.010","0.010","506.291"],["A","diesel","0","0.000","0.000","0.000"]]}}}`, çıkış 0.

Örnek 2 (GWP yok, tam yarı). Faktör uydurmadır.

Girdi: `{"table":{"columns":["fuel","litre"],"rows":[["Diesel","0.5"]]},"activity_column":"litre","key_column":"fuel","gases":["CO2"],"factors":{"Diesel":{"CO2":"2.5"}},"decimals":1}`

- 0.5 × 2.5 = 1.25 → `half_up` 1 basamak → `1.3`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["fuel","litre","CO2_kg"],"rows":[["Diesel","0.5","1.3"]]}}}`, çıkış 0.

Örnek 3 (geçersiz). Örnek 2'de satır `["diesel","0.5"]` olursa `diesel` anahtarı tabloda yoktur (harf duyarlı) → `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. `factors` `{"Diesel":{}}` olsaydı (CO2 faktörü eksik) aynı hata verilirdi.
