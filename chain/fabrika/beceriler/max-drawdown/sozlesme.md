# max-drawdown 0.1.0 sözleşmesi

Görev: zaman sırasıyla verilmiş bir değer serisinde her satır için koşan tepeyi (o satıra kadarki en büyük değer) ve tepeden düşüşü (kesir) hesaplar ve iki yeni sütun olarak en sona ekler; en büyük düşüş, düşüş sütununun en küçük değeridir. Kaynak: tepe-dip düşüşünün genel tanımı; aynı kavram ABD emtia havuzu açıklama kuralında 17 CFR 4.10(k) ("drawdown" ve "worst peak-to-valley drawdown", CFTC düzenlemesi, ABD hükümeti metni, kamu malı) tanımlıdır. Hiçbir metin, tablo ya da kod kopyalanmamıştır; tanımlar bu sözleşmenin kendi sözleriyledir.

Bu beceri yatırım tavsiyesi, alım-satım emri ya da SPK lisanslı yatırım danışmanlığı değildir; yalnız verilen seriyle aritmetik yapar.

Girdi: `{"table": ortak tablo, "label_column": ad, "value_column": ad, "running_peak_column": ad, "drawdown_column": ad, "decimals": tam sayı}`; beş alanın hepsi zorunludur, başka alan yok.

## Kapsam

- Bir satır bir gözlemdir (ör. dönem sonu portföy ya da birim pay değeri). Satır sırası zaman sırasıdır; beceri sıralama yapmaz. Gerekirse zincirde önce `table-sort-rows` ile sıralanır.
- Etiket sütunu (kimlik ya da tarih) yalnız okuma içindir: hesaba girmez, içeriği denetlenmez.
- i'inci satırın (1'den) değeri x_i olsun. Koşan tepe T_i = max(x_1, …, x_i). Düşüş D_i = (x_i − T_i) / T_i; D_i ya 0 ya da eksi bir kesirdir ve −1'den büyüktür (`-0.25` = tepeden %25 aşağıda).
- En büyük düşüş (MDD), D_i değerlerinin en küçüğüdür: "düşüş sütununun en küçüğü". Ayrı özet satırı ya da ayrı tablo üretilmez; MDD gerektiğinde zincirde düşüş sütunundan okunur. Bilgi için: en küçük kesin D_i birden çok satırda varsa dip, bunların ilki (en küçük i) sayılır; o dibin tepesi, koşan tepe hücresinin gösterdiği satırdır (aşağıya bakın). Yuvarlama tekdüze olduğundan yazılmış sütunun en küçüğü, kesin MDD'nin yuvarlanmışına eşittir; ancak yuvarlanmış değerlerde ek eşitlikler görülebilir, dip satırı kesin değerlere göre belirlenir.
- Kapsam dışı: toparlanma (eski tepeye dönüş) süresi, düşüş süresi, Calmar ya da benzeri oranlar, getiri serisinden değer serisi üretme (kümülatif bileşik getiri), birden çok serinin gruplanarak işlenmesi (tablo tek seridir).

## Girdi kuralları

- Ortak tablo: `{"columns": [ad, ...], "rows": [[hücre, ...], ...]}`. Sütun adları boş olmayan, birbirinden farklı JSON metinleridir; her satır başlık genişliğindedir; bütün hücreler (adı geçmeyen sütunlarda da) JSON metnidir. Metin olmayan hücre (sayı, `null`, `true`) girdiyi geçersiz yapar.
- Adlar birebir dizgidir: kırpma ve Unicode normalleştirmesi yok, harf duyarlı (`Deger` ≠ `deger`); yalnız `""` boş sayılır ve geçersizdir; yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve birebir eşleşir.
- `label_column` ve `value_column` tabloda vardır ve birbirinden farklıdır. `running_peak_column` ve `drawdown_column` tabloda yoktur ve birbirinden farklıdır.
- Etiket hücreleri denetlenmez: boş (`""`) etiket ve yinelenen etiket geçerlidir, olduğu gibi kopyalanır.
- Değer hücresi ondalık metin ve > 0 (`"0"`, `"-0"`, eksi değer, `""` ve boşluk içeren hücre geçersiz).
- `decimals` JSON tam sayısıdır, 0–8 (`4.0`, `"4"`, `true` geçersiz) ve satır olmasa da doğrulanır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; binlik ayraç, boşluk, `+` ve üs yok).
- Adı geçmeyen sütunların içeriği denetlenmez ve olduğu gibi kopyalanır.

## Hesap

- Karşılaştırmalar ve bölme kesin yapılır (Fraction ya da tam Decimal karşılaştırması; kayan nokta yok).
- Koşan tepe yalnız kesin büyük değer görülünce yenilenir: satır 1'de tepe x_1'dir; sonraki satırda x_i > T_(i−1) ise tepe x_i olur, değilse (eşitlik dahil) önceki tepe kalır. Böylece tepe, o değere ilk ulaşan satırdır.
- Koşan tepe hücresi, tepe satırının değer hücresinin bayt bayt kopyasıdır; yeniden biçimlenmez ve yuvarlanmaz (`"130"` tepeyken sonra gelen `"130.0"` tepeyi değiştirmez ve hücrede `"130"` kalır; `"0130"` geldiyse `"0130"` yazılır).
- Düşüş D_i kesin değerinden `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa: `-0.125`→`-0.13`) yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Negatif sıfır yazılmaz: sıfıra yuvarlanan küçük düşüş ve sıfır düşüş `0.00…` olarak yazılır. |D_i| < 1 olduğundan yazılan değer her zaman 32 tam basamak sınırına sığar.
- Belirlenimli: saat, yerel ayar ya da ortam kullanılmaz; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Çıkış

- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Sütun sırası: girdi sütunları kendi sıralarıyla, sonra `running_peak_column`, `drawdown_column`. Satır sırası ve bütün girdi hücreleri bayt bayt değişmez.
- Satırsız tablo (`"rows": []`): alanlar yine doğrulanır; yalnız iki sütun adı eklenir, satırsız sonuç döner.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Zincir: tablo `csv-table-read` ile okunur; sonuç `table-threshold-flag` (ör. düşüş −0.2'nin altında mı), `table-sort-rows`, `table-xlsx-write` gibi ortak tablo becerilerine aynen verilebilir.

## Örnekler (elle hesaplanmış)

### Örnek 1: yeni tepe, eşit değer ve eşit en büyük düşüş, `decimals` 4

Girdi:

```json
{"table":{"columns":["tarih","deger"],"rows":[["d1","100"],["d2","120"],["d3","90"],["d4","130"],["d5","104"],["d6","130.0"],["d7","97.5"]]},"label_column":"tarih","value_column":"deger","running_peak_column":"tepe","drawdown_column":"dusus","decimals":4}
```

Elle hesap:

- d1: tepe `100`, düşüş 0 → `0.0000`. d2: 120 > 100, tepe `120`, `0.0000`.
- d3: tepe `120`, (90 − 120) / 120 = −0.25 → `-0.2500`.
- d4: 130 > 120, tepe `130`, `0.0000`. d5: (104 − 130) / 130 = −0.2 → `-0.2000`.
- d6: 130.0 = 130, kesin büyük değil; tepe `130` kalır (hücre d4'ün metni), düşüş 0 → `0.0000`.
- d7: (97.5 − 130) / 130 = −0.25 → `-0.2500`.
- MDD = −0.25; d3 ve d7'de eşit, ilk görülen dip d3, tepesi d2 (120).

Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["tarih","deger","tepe","dusus"],"rows":[["d1","100","100","0.0000"],["d2","120","120","0.0000"],["d3","90","120","-0.2500"],["d4","130","130","0.0000"],["d5","104","130","-0.2000"],["d6","130.0","130","0.0000"],["d7","97.5","130","-0.2500"]]}}}
```

### Örnek 2: tam yarıda yuvarlama ve negatif sıfır, `decimals` 2

Girdi:

```json
{"table":{"columns":["no","v","not"],"rows":[["1","8",""],["2","7","x"],["2","7.9999",""],["4","9",""],["5","7.875","y"]]},"label_column":"no","value_column":"v","running_peak_column":"rp","drawdown_column":"dd","decimals":2}
```

Elle hesap:

- Satır 1: tepe `8`, `0.00`.
- Satır 2: (7 − 8) / 8 = −0.125, tam yarıda sıfırdan uzağa → `-0.13`.
- Satır 3: (7.9999 − 8) / 8 = −0.0000125 → yuvarlanınca sıfır, `-0.00` yazılmaz → `0.00`.
- Satır 4: 9 > 8, tepe `9`, `0.00`.
- Satır 5: (7.875 − 9) / 9 = −1.125 / 9 = −0.125 → `-0.13`.
- Yinelenen etiket (`"2"` iki kez) ve boş "not" hücreleri denetlenmez, kopyalanır. MDD = −0.125, ilk dip 2. satır.

Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["no","v","not","rp","dd"],"rows":[["1","8","","8","0.00"],["2","7","x","8","-0.13"],["2","7.9999","","8","0.00"],["4","9","","9","0.00"],["5","7.875","y","9","-0.13"]]}}}
```

### Geçersiz örnekler

Hepsi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2:

- Değer `"0"`, `"-3"`, `""` ya da `"1 000"`; `label_column` ile `value_column` aynı ad; `value_column` tabloda yok (`"Deger"` ≠ `"deger"`).
- `drawdown_column` tabloda zaten var; `running_peak_column` ile `drawdown_column` aynı ad; `decimals` `9` ya da `"4"`; fazla alan.
