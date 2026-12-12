# injection-output-rate 0.1.0 sözleşmesi

Görev: her satırda enjeksiyon kalıplama çevrim süresini (faz sürelerinin toplamı, saniye) ve bu çevrim süresi ile göz sayısından saatlik çıktıyı (adet/saat) hesaplar ve iki yeni sütun olarak en sona ekler. Kaynak: enjeksiyon kalıplamanın kamuya açık çevrim tanımı (çevrim süresi, bir kalıp açma-kapama döngüsündeki faz sürelerinin toplamıdır; her çevrimde göz sayısı kadar parça çıkar) ve saat = 3600 s (SI, NIST SP 811, ABD hükümeti yayını, kamu malı); saatlik çıktı = 3600 / çevrim süresi × göz sayısı. Yalnız tanım ve formül alınmıştır; uygulama bağlamındaki depolardan kod alınmamıştır.

Girdi: `{"table": ortak tablo, "time_columns": [ad, ...], "cavities": {"column": ad} | {"constant": ondalık metin}, "cycle_column": ad, "rate_column": ad, "decimals": 0–8 tam sayı}`; hepsi zorunludur; `cavities` nesnesinde tam olarak bir alan (`column` ya da `constant`); başka alan yok.

## Kapsam ve iki uygulama

- Tek işlev: çevrim süresinden saatlik çıktıya giden tek dönüşüm. Çevrim süresi ara değer olarak da yazılır; beceri her çağrıda iki sütunu birlikte yazar, mod ya da seçim alanı yoktur.
- Çevrim fazlara bölünmüşse (doldurma, ütüleme, soğuma, kalıp açma-kapama, çıkarma vb.) her faz bir sütundur ve `time_columns` bu sütunların listesidir. Çevrim süresi doğrudan verilmişse `time_columns` tek öğeli listedir (`["cycle_s"]`); toplam o tek değere eşittir.
- 007-02 (çevrim süresi): `cycle_column` sütunu kullanılır; göz sayısı bilinmiyorsa `{"constant":"1"}` verilir.
- 007-01 (göz başına saatlik çıktı): göz başına (tek gözün) saatlik çıktısı için `{"constant":"1"}`, kalıbın toplam saatlik çıktısı için gerçek göz sayısı verilir.
- Kapsam dışı: verim, fire, duruş, vardiya/gün çıktısı (gerekirse sonra table-column-multiply ile), birim dönüşümü (fazlar saniye olmalıdır), faz örtüşmesi (fazlar toplanır, örtüşme düşülmez).

## Girdi değerleri

- Faz süreleri (`time_columns` sütunlarının hücreleri): saniye; ondalık metin, her biri ≥ 0 (`0` bu çevrimde olmayan faz için serbesttir). Bir satırın faz toplamı > 0 olmalıdır; toplam 0 ise girdi geçersizdir.
- `time_columns`: en az 1 öğe; öğeler boş olmayan ve birbirinden farklı adlardır (birebir dizgi eşitliği); liste sırası sonucu değiştirmez.
- Göz sayısı: ondalık metin, tam sayı değerli (`4.0` tam sayıdır ve 4 sayılır, `4.5` geçersiz) ve > 0. `constant` verilmişse satır olmasa da doğrulanır; `column` verilmişse her satırda ayrı doğrulanır ve satırdan satıra farklı olabilir.
- `decimals`: JSON tam sayısı, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true` geçersiz); satır olmasa da doğrulanır. Yalnız saatlik çıktıya uygulanır.

## Hesap

- Faz değerleri metinden kesin değere çevrilir (Fraction ya da kesin Decimal); kayan nokta yoktur.
- Çevrim süresi C = faz değerlerinin kesin toplamı. Yuvarlanmaz: girdiler en çok 8 kesir basamaklı olduğundan toplam da kesindir. En kısa biçimde yazılır (sondaki kesir sıfırları ve boş kalan nokta atılır: `22.0`→`22`, `18.250`→`18.25`, `32.00`→`32`).
- Saatlik çıktı R = 3600 × göz / C, kesin kesir olarak hesaplanır ve bir kez `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa; tam yarı yalnız kesin değer tam yarıysa olur: 3600/32 = 112.5, `decimals` 0 → `113`; `half_even` `112` verirdi). Her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz; 900, `decimals` 1 → `900.0`). Tam parça sayısına aşağı yuvarlama yapılmaz.
- 32 tam basamak sınırı: C ya da yuvarlanmış R 32 tam basamağı aşarsa (≥ 10^32) girdi geçersizdir. C ve kesin R > 0 olduğundan `-0` hiçbir zaman yazılmaz. Çok uzun çevrimde yuvarlanmış R sıfıra inebilir (ör. C = 100000, göz 1, `decimals` 0 → 0.036 → `0`); bu geçerli bir sonuçtur, girdi geçersiz sayılmaz.

## Çıkış

- `{"table": ortak tablo}`; sütunlar: girdi sütunları aynı sırayla, sonra `cycle_column`, sonra `rate_column`. Satırlar girdi sırasıyla; girdi hücreleri birebir korunur (faz hücreleri de yeniden yazılmaz).
- Satırsız tablo: yalnız iki sütun adı eklenir, satır yoktur. `cavities` sabiti, `decimals` ve ad kuralları satır olmasa da doğrulanır.

## Adlar, hücreler ve ortak kurallar

- Adlar boş olmayan JSON dizgileridir; kırpma yapılmaz, harf duyarlıdır (`Fill` ile `fill` farklı sütundur); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve tabloda birebir aranır.
- `time_columns` öğeleri ve `cavities.column` (verilmişse) tabloda vardır ve hepsi birbirinden farklıdır (göz sütunu faz listesinde de geçemez). `cycle_column` ile `rate_column` tabloda yoktur ve birbirinden farklıdır.
- Boş hücre (`""`) ya da boşluk içeren hücre adı geçen sütunlarda ondalık desene uymadığı için geçersizdir; varsayılan değer (ör. eksik faz için 0) yoktur.
- Adı geçmeyen sütunların hücreleri denetlenmez (yalnız ortak tablo şemasındaki "her hücre JSON dizgisi" kuralı uygulanır) ve aynen taşınır.
- Anahtar teklik denetimi yoktur: aynı parça ya da kalıp adının birden çok satırda geçmesi serbesttir; satırlar bağımsız hesaplanır. Girdi JSON'unda yinelenen anahtar standart gereği `INVALID_JSON` hatasıdır (bu becerinin kuralı değildir).
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; başta/sonda boşluk, `+`, üs gösterimi, virgül geçersiz; `-0` sıfırdır); hücreler ve `constant` değeri buna uyar.
- Her satır başlık genişliğindedir; başlık adları boş değil ve benzersizdir.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: kesin aritmetik; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Örnekler (elle hesap)

1. Fazlı çevrim (007-02), sabit göz, `decimals` 1. Girdi: `{"table":{"columns":["part","fill","pack","cool","open"],"rows":[["P1","1.2","3.5","12.8","4.5"],["P2","1.10","3.5","10","3.65"],["P3","2.15","0","15.6","3.25"]]},"time_columns":["fill","pack","cool","open"],"cavities":{"constant":"4"},"cycle_column":"cycle_s","rate_column":"pcs_h","decimals":1}`.
   Hesap: P1: C = 1.2 + 3.5 + 12.8 + 4.5 = 22 → `22`; R = 3600 × 4 / 22 = 7200/11 = 654.5454… → `654.5`. P2: C = 1.10 + 3.5 + 10 + 3.65 = 18.25 → `18.25`; R = 14400 / 18.25 = 789.0410… → `789.0`. P3: C = 2.15 + 0 + 15.6 + 3.25 = 21 → `21`; R = 14400 / 21 = 4800/7 = 685.7142… → `685.7`.
   Çıktı: `{"ok":true,"result":{"table":{"columns":["part","fill","pack","cool","open","cycle_s","pcs_h"],"rows":[["P1","1.2","3.5","12.8","4.5","22","654.5"],["P2","1.10","3.5","10","3.65","18.25","789.0"],["P3","2.15","0","15.6","3.25","21","685.7"]]}}}`, çıkış 0.
2. Doğrudan çevrim süresi (007-01), sütundan göz, `decimals` 0. Girdi: `{"table":{"columns":["mold","cycle","cav"],"rows":[["K1","32.00","1"],["K2","24.5","8.0"],["K3","45","16"]]},"time_columns":["cycle"],"cavities":{"column":"cav"},"cycle_column":"C","rate_column":"R","decimals":0}`.
   Hesap: K1: C = `32`; R = 3600 × 1 / 32 = 112.5 → `113` (tam yarı, `half_up`). K2: göz `8.0` = 8; C = `24.5`; R = 28800 / 24.5 = 57600/49 = 1175.5102… → `1176`. K3: C = `45`; R = 57600 / 45 = 1280 → `1280`.
   Çıktı: `{"ok":true,"result":{"table":{"columns":["mold","cycle","cav","C","R"],"rows":[["K1","32.00","1","32","113"],["K2","24.5","8.0","24.5","1176"],["K3","45","16","45","1280"]]}}}`, çıkış 0.
3. Satırsız: örnek 1'in `rows` alanı `[]` → `{"ok":true,"result":{"table":{"columns":["part","fill","pack","cool","open","cycle_s","pcs_h"],"rows":[]}}}`, çıkış 0. Satırsız olsa da `{"constant":"0"}` ya da `{"constant":"2.5"}` göz sabiti INVALID_INPUT verir.
4. Geçersiz (her biri INVALID_INPUT, çıkış 2): bütün fazları `0` olan satır (C = 0); faz hücresi `"-1"`, `""`, `" 3"` ya da `"3,5"`; göz hücresi `"0"` ya da `"2.5"`; `time_columns` `[]` ya da `["fill","fill"]`; `cavities` `{"column":"cav","constant":"4"}` (iki alan) ya da göz sütununun `time_columns` içinde de geçmesi; `cycle_column` tabloda zaten var ya da `rate_column` ile aynı; `decimals` `9` ya da `"1"`; `mode` gibi fazladan alan.
