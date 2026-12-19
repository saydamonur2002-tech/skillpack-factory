# battery-sizing 0.1.0 sözleşmesi

Görev: her satırda günlük enerji ihtiyacı, otonomi gün sayısı, deşarj derinliği, sistem gerilimi ve isteğe bağlı verimden gerekli akü bankası kapasitesini (Ah) ve kullanılabilir enerjiyi (Wh), tek akü kapasitesi verilmişse paralel akü sayısını hesaplar ve yeni sütunlar olarak en sona ekler. Kaynak: genel tanım; otonomi gün sayısı ve izin verilen deşarj derinliğiyle akü bankası boyutlandırma, C = E · gün / (DoD · η · V). Sıcaklık düzeltmesi, yaşlanma payı ve deşarj hızına bağlı kapasite düzeltmesi bu tanıma dahil değildir.

Girdi: `{"table": ortak tablo, "energy_column": ad, "days_column": ad, "dod_column": ad, "voltage_column": ad, "efficiency_column": ad, "unit_capacity_column": ad, "decimals": 0–8 tam sayı}`; `efficiency_column` ve `unit_capacity_column` isteğe bağlı ve birbirinden bağımsızdır, diğerleri zorunludur; başka alan yok; verilen bütün sütun adları birbirinden farklıdır.

- Birimler: E Wh/gün (yükün günlük enerji ihtiyacı); gün sayısı birimsiz (kesirli olabilir: `1.5`); DoD birimsiz oran (yüzde değil: %50 için `0.5`); V volt (akü bankası nominal gerilimi); η birimsiz oran (akü ve inverter zincirinin toplam verimi); tek akü kapasitesi Ah (aynı V geriliminde bir paralel kolun kapasitesi). Birim dönüşümü yoktur.
- Değer koşulları (her satırda; hepsi ondalık metin): E > 0; gün > 0; 0 < DoD ≤ 1; V > 0; `efficiency_column` verilmişse 0 < η ≤ 1; `unit_capacity_column` verilmişse tek akü kapasitesi > 0.
- `efficiency_column` verilmezse her satırda η = 1 alınır. Verilmişse o sütunun her hücresi geçerli bir η olmalıdır: boş hücre `""` varsayılan 1 sayılmaz, geçersizdir.
- Hesap (kesin; Fraction ya da yeterli duyarlıklı Decimal, ara yuvarlama yok, kayan nokta yok):
  - `capacity_ah` = C = E · gün / (DoD · η · V)
  - `usable_wh` = C · V · DoD (deşarj derinliği içinde bankadan çekilebilen enerji; kesin olarak E · gün / η'ya eşittir)
  - `battery_count` = ceil(C / tek akü kapasitesi) (yalnız `unit_capacity_column` verilmişse)
- ceil kesin C'den alınır, yuvarlanmış `capacity_ah` hücresinden değil. Bölüm tam sayıysa ceil o sayıdır (400 / 200 = 2 → `2`). Seri akü sayısı (V / tek akü gerilimi) bu becerinin kapsamı dışındadır.
- Yazım: `capacity_ah` ve `usable_wh` kendi kesin değerinden `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `12.5`, `decimals` 0 → `13`) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok). `battery_count` ondalıksız tam sayı metnidir (ör. `4`). Bütün sonuçlar > 0'dır.
- Çıkış sütunları (bu sırayla en sona eklenir): `capacity_ah`, `usable_wh`, ardından verilmişse `battery_count`.
- Yazılan bir hücre desenin tam basamak sınırını (32) aşarsa (yuvarlamadan doğan elde dahil) bütün girdi INVALID_INPUT olur.
- `decimals` JSON tam sayısıdır (`2.0`, `"2"`, `true`, `null` geçersiz), 0 ≤ `decimals` ≤ 8, ve satır olmasa da doğrulanır. İsteğe bağlı sütun alanı verilirse JSON dizgisi olmalıdır; `null` geçersizdir (alan yok sayılmaz).
- Satırlar birbirinden bağımsızdır; anahtar ya da gruplama yoktur, aynı değerli satırlar ayrı ayrı hesaplanır.
- Çıktı `{"ok":true,"result":{"table":{"columns":[...], "rows":[...]}}}`: girdi tablosunun bütün sütunları aynı sırada ve aynı içerikle, ardından yeni sütunlar; satır sırası değişmez.
- Satırsız tablo: yalnız yeni sütun adları (2 ya da 3) eklenir (`rows` boş dizi).
- Eklenecek yeni sütun adları girdi tablosunda birebir eşitlikle bulunursa girdi geçersizdir; harf duyarlıdır. `unit_capacity_column` verilmemişken tabloda `battery_count` adlı sütun bulunması sorun değildir.
- Sütun adları birebir dizgi eşitliğiyle eşlenir: harf duyarlıdır, kırpma yapılmaz. Yalnız boşluktan oluşan ad (ör. `" "`) boş değildir ve sıradan bir ad gibi kullanılır; boş ad `""` geçersizdir. Adı geçen her sütun tabloda bulunmalıdır.
- Ortak tablo: `columns` en az bir öğeli, öğeleri boş olmayan ve birebir eşitlikle benzersiz dizgiler (yinelenen başlık geçersiz); her satır başlık genişliğinde; bütün hücreler JSON dizgisidir.
- Yalnız adı geçen sütunların hücreleri denetlenir; diğer sütunların hücreleri (boş dahil, herhangi bir dizgi) denetlenmez ve aynen kopyalanır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Boş hücre `""`, baştaki ya da sondaki boşluk, `+` işareti, `.5` ya da `5.` biçimi, üs gösterimi ve virgül ayraç desene uymaz.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Yinelenen JSON anahtarı standart §5.2 gereği `INVALID_JSON`'dur, bu sözleşmenin INVALID_INPUT kuralına girmez.
- Belirlenimli: aynı girdi her işletim sisteminde, saat diliminde ve yerel ayarda bayt bayt aynı çıktıyı verir.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örnek 1 (verim ve tek akü kapasitesi sütunu var, `decimals` 2):

```json
{"table":{"columns":["sistem","e","gun","dod","v","eta","birim"],"rows":[["ev","2400","2","0.5","24","1","200"],["kulübe","1000","3","0.8","12","0.9","100"]]},"energy_column":"e","days_column":"gun","dod_column":"dod","voltage_column":"v","efficiency_column":"eta","unit_capacity_column":"birim","decimals":2}
```

- ev: C = 2400 · 2 / (0.5 · 1 · 24) = 4800 / 12 = 400 → `400.00`; kullanılabilir = 400 · 24 · 0.5 = 4800 → `4800.00`; sayı = ceil(400 / 200) = ceil(2) = `2`.
- kulübe: C = 1000 · 3 / (0.8 · 0.9 · 12) = 3000 / 8.64 = 347.2222… → `347.22`; kullanılabilir = 3000 / 0.9 = 3333.3333… → `3333.33`; sayı = ceil(347.2222… / 100) = ceil(3.4722…) = `4`.

```json
{"ok":true,"result":{"table":{"columns":["sistem","e","gun","dod","v","eta","birim","capacity_ah","usable_wh","battery_count"],"rows":[["ev","2400","2","0.5","24","1","200","400.00","4800.00","2"],["kulübe","1000","3","0.8","12","0.9","100","347.22","3333.33","4"]]}}}
```

Örnek 2 (isteğe bağlı sütunlar yok → η = 1, `battery_count` yok; `decimals` 0, tam yarı):

```json
{"table":{"columns":["id","wh","gun","dod","v"],"rows":[["a","100","1","1","8"],["b","1200","1.5","0.6","48"]]},"energy_column":"wh","days_column":"gun","dod_column":"dod","voltage_column":"v","decimals":0}
```

- a: C = 100 · 1 / (1 · 1 · 8) = 12.5 → tam yarı, `half_up` → `13` (`half_even` olsaydı `12`); kullanılabilir = 12.5 · 8 · 1 = 100 → `100`.
- b: C = 1200 · 1.5 / (0.6 · 1 · 48) = 1800 / 28.8 = 62.5 → `63`; kullanılabilir = 62.5 · 48 · 0.6 = 1800 → `1800`.

```json
{"ok":true,"result":{"table":{"columns":["id","wh","gun","dod","v","capacity_ah","usable_wh"],"rows":[["a","100","1","1","8","13","100"],["b","1200","1.5","0.6","48","63","1800"]]}}}
```

Örnek 3 (geçersiz): Örnek 1'de bir `dod` hücresi `"0"` ya da `"1.5"` (0 < DoD ≤ 1 değil), bir `eta` hücresi `""` (boş hücre) ya da `"days_column"` tabloda olmayan bir ad olursa sonuç `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
