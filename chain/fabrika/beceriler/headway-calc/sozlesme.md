# headway-calc 0.1.0 sözleşmesi

Görev: her satırda (bir hat ya da servis dönemi) tur süresi, araç sayısı ve sefer aralığı arasındaki tur süresi = araç sayısı × aralık bağıntısını, istenen moda göre ya aralık için (araç sayısı verili) ya araç sayısı için (hedef aralık verili) çözer ve yeni iki sütunu en sona ekler. Kaynak: toplu taşıma ve demiryolu işletme planlamasında genel bilinen tur süresi–araç–aralık bağıntısı (aralık = tur süresi / araç sayısı; saatte sefer = 60 / aralık; gerekli araç = tavan(tur süresi / hedef aralık)); kamu malı genel yöntem, kendi sözlerimizle.

`mode` bağımsız işler arasında seçim değildir: iki mod aynı bağıntının belgelenmiş iki çözüm yönüdür (standart §3, aynı dönüşümün parametresi).

Girdi: `{"table": ortak tablo, "mode": "headway" | "fleet", "cycle_column": ad, "decimals": 0–8 tam sayı, ...moda özgü alanlar}`; başka alan yok.

- `mode` `"headway"` ise ayrıca tam olarak `vehicles_column`, `headway_column`, `trips_per_hour_column` verilir.
- `mode` `"fleet"` ise ayrıca tam olarak `target_headway_column`, `fleet_column`, `actual_headway_column` verilir.
- Moda ait olmayan alan verilirse (ör. `"headway"` modunda `target_headway_column` ya da `fleet_column`) ya da moda ait alan eksikse girdi geçersizdir. `mode` bu iki metinden biri değilse (harf duyarlı: `"Headway"` geçersiz) girdi geçersizdir.
- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; sütun adları boş olmayan, birbirinden farklı metinlerdir; her satır başlık genişliğindedir; her hücre JSON metnidir (sayı, `null`, `true`/`false` geçersiz).
- Sütun adları birebir dizgi eşitliğiyle eşleşir: harf duyarlıdır, kırpma yapılmaz. İstekteki her ad alanı boş olmayan JSON metnidir; yalnız boşluktan oluşan ad boş sayılmaz, birebir kullanılır.
- İki girdi sütunu (`cycle_column` ile `vehicles_column` ya da `target_headway_column`) tabloda vardır ve birbirinden farklıdır. İki yeni sütun tabloda yoktur ve birbirinden farklıdır. Adı geçmeyen sütunlar denetlenmez ve aynen korunur.
- Tur süresi ondalık metin ve > 0 dakika: gidiş + dönüş seyir süresi artı uç duraklardaki dönüş beklemesi; bu toplamı kullanıcı hesaplar, beceri bileşenlere ayırmaz. Birim dakikadır; birim dönüşümü yoktur.
- Araç sayısı hücresi `^[1-9][0-9]{0,31}$` desenine uyan pozitif tam sayı metnidir (`"6"` geçerli; `"0"`, `"06"`, `"+6"`, `"6.0"`, `" 6"`, `""` geçersiz).
- Hedef aralık ondalık metin ve > 0 dakika.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve > 0 koşulunu sağlamaz).
- `decimals` JSON tam sayısıdır, 0–8 (`2.0`, `"2"`, `true` geçersiz); iki modda da zorunludur ve satır olmasa da doğrulanır.

Hesap (kesin, Fraction; kayan nokta yok); C = tur süresi:

- `"headway"`: aralık h = C / N (N araç sayısı); saatte sefer = 60 / h = 60 × N / C, kesin h'den hesaplanır (yuvarlanmış aralıktan değil). İkisi de `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa: `2.125`→`2.13`) yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Yeni sütun sırası: `headway_column`, `trips_per_hour_column`.
- `"fleet"`: gerekli araç N = tavan(C / H) (H hedef aralık), en küçük tam sayı ≥ C / H; C / H tam sayıysa N = C / H (tavan aynı değer). N ondalıksız tam sayı metni olarak yazılır. Gerçek aralık = C / N, `decimals` kesir basamağına `half_up` ile yuvarlanır ve tam `decimals` basamakla yazılır; gerçek aralık her zaman ≤ H'dir. Yeni sütun sırası: `fleet_column`, `actual_headway_column`.
- Yazılacak değerlerden biri 32 tam basamağı aşarsa girdi geçersizdir.

Çıkış: girdi sütunları ve satır sırası aynen korunur; iki yeni sütun en sona eklenir. Satırsız tablo: yalnız iki sütun adı eklenir.

Kapsam dışı: yedek araç, bakım payı, saate göre değişen talep, sinyal blok kapasitesi, güvenlik (fren) aralığı ve hat kapasitesi denetimi. Beceri yalnız bu aritmetik bağıntıyı çözer; işletme onayı, güvenlik kararı ya da hukuki görüş vermez.

Belirlenimli: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Örnek 1 (`"headway"`, `decimals` 2)

Girdi:

```json
{"table":{"columns":["line","cycle_min","vehicles"],"rows":[["L1","90","6"],["L2","100","7"],["L3","8.5","4"]]},"mode":"headway","cycle_column":"cycle_min","vehicles_column":"vehicles","headway_column":"headway_min","trips_per_hour_column":"trips_per_hour","decimals":2}
```

Elle hesap: L1: 90 / 6 = 15 → `15.00`; 60 × 6 / 90 = 4 → `4.00`. L2: 100 / 7 = 14.2857… → `14.29`; 60 × 7 / 100 = 4.2 → `4.20` (yuvarlanmış 14.29'dan 60 / 14.29 = 4.1987… değil). L3: 8.5 / 4 = 2.125 → tam yarı → `2.13`; 60 × 4 / 8.5 = 28.2352… → `28.24`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["line","cycle_min","vehicles","headway_min","trips_per_hour"],"rows":[["L1","90","6","15.00","4.00"],["L2","100","7","14.29","4.20"],["L3","8.5","4","2.13","28.24"]]}}}
```

## Örnek 2 (`"fleet"`, `decimals` 1)

Girdi:

```json
{"table":{"columns":["hat","tur_dk","hedef_dk"],"rows":[["A","90","15"],["B","100","15"],["C","61","10"]]},"mode":"fleet","cycle_column":"tur_dk","target_headway_column":"hedef_dk","fleet_column":"arac","actual_headway_column":"gercek_aralik","decimals":1}
```

Elle hesap: A: 90 / 15 = 6 tam → tavan 6; 90 / 6 = 15 → `15.0`. B: 100 / 15 = 6.666… → 7; 100 / 7 = 14.2857… → `14.3`. C: 61 / 10 = 6.1 → 7; 61 / 7 = 8.7142… → `8.7`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["hat","tur_dk","hedef_dk","arac","gercek_aralik"],"rows":[["A","90","15","6","15.0"],["B","100","15","7","14.3"],["C","61","10","7","8.7"]]}}}
```

## Örnek 3 (moda ait olmayan alan → geçersiz)

Örnek 1'deki isteğe `"target_headway_column":"hedef_dk"` eklenirse çıktı `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Geçersiz girdi

Aşağıdakilerin her biri INVALID_INPUT verir: zorunlu alan eksik, fazladan alan ya da moda ait olmayan alan, yanlış JSON tipi; `mode` geçersiz; adı geçen sütun tabloda yok; iki girdi sütunu aynı; yeni sütun tabloda var ya da iki yeni sütun aynı; tablo başlığı ya da satır genişliği kurala uymuyor; metin olmayan hücre; tur süresi ya da hedef aralık desen dışı ya da ≤ 0 (boş hücre dahil); araç sayısı desen dışı; `decimals` tam sayı değil ya da 0–8 dışında; yazılacak değer 32 tam basamağı aşıyor. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.

Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
