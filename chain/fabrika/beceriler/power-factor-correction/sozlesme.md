# power-factor-correction 0.1.0 sözleşmesi

Görev: her satırda aktif güç P, mevcut güç faktörü pf1 ve hedef güç faktörü pf2'den, güç faktörünü pf1'den pf2'ye çıkarmak için gereken kondansatör gücünü Qc = P·(tan φ1 − tan φ2) hesaplar ve tek yeni sütun olarak en sona ekler. Diğer sütunlar ve satır sırası değişmez. Kaynak: genel elektrik tanımı; sinüzoidal sistemde güç faktörü pf = cos φ, reaktif güç Q = P·tan φ ve tan φ = √(1 − pf²)/pf; kompanzasyon için gereken reaktif güç iki durumdaki reaktif gücün farkıdır. Belirli bir standarda ya da yayına dayanmaz. Kod alınmamıştır; yalnız tanım ve formül.

**Doğruluk sınırı:** sonuç yalnız verilen P, pf1 ve pf2 kadar doğrudur. Beceri harmonikleri (bozulma güç faktörü), kapasitif/endüktif ayrımını, gerilim düzeyini, kondansatör kademe değerlerini, rezonansı ya da standart kondansatör boyutuna yuvarlamayı modellemez; pf değerleri endüktif (geride) yük için kabul edilir. Birim dönüşümü yoktur: P kW verilirse Qc kVAr, P W verilirse Qc VAr olur.

Zincirdeki yeri (uygulama 015-02): `csv-table-read` → `power-factor-correction` → `table-xlsx-write`.

Girdi: `{"table": ortak tablo, "power_column": ad, "pf_current_column": ad, "pf_target": {"column": ad} | {"constant": ondalık metin}, "output_column": ad, "decimals": 0–8 tam sayı}`; altı alanın altısı da zorunludur; başka alan yok. `pf_target` nesnesinde tam olarak bir alan (`column` ya da `constant`) bulunur, başka alan yok.

## Parametreler

- `power_column`, `pf_current_column`, `output_column` ve (verilmişse) `pf_target.column` boş olmayan JSON metinleridir. `power_column`, `pf_current_column` ve `pf_target.column` birbirinden farklıdır ve tabloda vardır; `output_column` tabloda yoktur.
- `pf_target.constant` JSON metnidir (JSON sayısı `0.95` geçersiz), ondalık metin desenine uyar ve 0 < değer ≤ 1'dir; satır olmasa da doğrulanır.
- `decimals` JSON tam sayısıdır, 0 ≤ değer ≤ 8 (`2.0`, `"2"`, `true`, `9`, `-1` geçersiz); satır olmasa da doğrulanır.

## Geçerlilik kuralları (satır başına)

- P: `power_column` hücresi, ondalık metin, P ≥ 0 (`0` geçerlidir ve Qc = 0 verir; eksi P geçersizdir).
- pf1: `pf_current_column` hücresi, ondalık metin, 0 < pf1 ≤ 1 (`0`, `-0`, `-0.8`, `1.01` geçersiz; `1`, `1.0`, `1.00000000` geçerlidir ve 1 sayılır).
- pf2: `pf_target.column` hücresi ya da `pf_target.constant`, ondalık metin, 0 < pf2 ≤ 1.
- pf2 ≥ pf1 olmalıdır (sayısal değerle karşılaştırılır). pf2 < pf1 olan tek bir satır bütün girdiyi INVALID_INPUT yapar; beceri "kondansatör sökme" ya da eksi Qc yazmaz.
- pf2 = pf1 ise Qc = 0. pf2 = 1 ise tan φ2 = 0 (tam kompanzasyon). pf1 = 1 ise pf2 de 1 olmak zorundadır ve Qc = 0.

## Hesap (adım adım, belirlenimli)

Ara hesaplar Python `decimal` anlamıyla (General Decimal Arithmetic) şu bağlamda yapılır: `B = Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999)`. "Bağlamda" demek, işlemin sonucunun 50 anlamlı basamağa yarımda çifte yuvarlanması demektir (50 kesir basamağı değil, 50 anlamlı basamak). Kayan nokta kullanılmaz.

Her pf değeri (pf1 ve pf2 ayrı ayrı) için:

1. a = 1 − pf × pf. pf en çok 8 kesir basamaklıdır; a bu bağlamda kesindir.
2. r = √a, bağlamda karekök (`B.sqrt(a)`; sonuç 50 anlamlı basamağa doğru yuvarlanmış, yarımda çifte). a = 0 ise r = 0.
3. tan φ = r / pf, bağlamda bölme (`B.divide(r, pf)`).

Satır için:

4. d = tan φ1 − tan φ2, bağlamda çıkarma (`B.subtract`).
5. x = P × d, bağlamda çarpma (`B.multiply(P, d)`); P girdideki kesin değerdir.
6. Son adım: x, `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa) yuvarlanır (`x.quantize(10^-decimals, rounding=ROUND_HALF_UP)`; bu adımda başka yuvarlama yoktur). Yuvarlama yalnız bu 50 basamaklı x değerine bir kez uygulanır.

- Yazım: her zaman tam `decimals` kesir basamağıyla (`decimals` 0 ise nokta yazılmaz: `42`, `42.13`); Qc ≥ 0'dır, negatif sıfır yazılmaz (`0.00`).
- Yuvarlanmış sonucun tam kısmı 32 basamağı aşarsa bütün girdi geçersizdir (ör. çok küçük pf1 ve çok büyük P).
- Satırlar bağımsızdır; aynı değerler ya da aynı yük adı birden çok satırda gelirse her biri ayrı ve aynı biçimde hesaplanır; anahtar ya da yinelenme denetimi yoktur.

## Çıkış

- Başarı: `{"ok":true,"result":{"table": çıkış tablosu}}`, çıkış 0.
- Sütunlar: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden, ardından `output_column`. Satır sayısı ve sırası girdiyle aynıdır.
- Satırsız tablo: yalnız `output_column` adı eklenir, `rows` boş kalır (parametreler yine doğrulanır; `pf_target.column` tabloda olmalıdır).

## Ortak kurallar

- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre, `+0.8`, `.8`, `0.`, `0,8`, `8e-1`, `80%` geçersizdir. pf yüzde olarak değil, 0–1 kesri olarak verilir (`80` > 1 olduğundan geçersizdir).
- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir. Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı (`P` ile `p` farklı sütunlardır); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Yinelenen JSON anahtarı §5.2 gereği `INVALID_JSON`'dur; yinelenen sütun adı geçersizdir.
- Adı geçen sütunlarda kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: gömülü veri ve kayan nokta yoktur; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örnek 1 (sabit hedef pf2 = 0.95, `decimals` 2):

Girdi:
`{"table":{"columns":["yuk","P_kW","pf"],"rows":[["M1","100","0.8"],["M2","40","0.6"],["M3","75.5","0.95"],["M4","0.3","0.8"],["M5","12.5","0.5"]]},"power_column":"P_kW","pf_current_column":"pf","pf_target":{"constant":"0.95"},"output_column":"Qc_kVAr","decimals":2}`

Hesap: tan φ2 = √(1 − 0.9025)/0.95 = √0.0975/0.95 = 0.3122498999…/0.95 = 0.3286841051…
- M1: tan φ1 = √0.36/0.8 = 0.6/0.8 = 0.75; 100 × (0.75 − 0.3286841051…) = 42.1315894… → `42.13`.
- M2: tan φ1 = √0.64/0.6 = 0.8/0.6 = 1.3333…; 40 × (1.3333… − 0.3286841…) = 40.1859691… → `40.19`.
- M3: pf1 = pf2 → d = 0 → `0.00`.
- M4: 0.3 × 0.4213158948… = 0.1263947… → `0.13`.
- M5: tan φ1 = √0.75/0.5 = 1.7320508075…; 12.5 × (1.7320508075… − 0.3286841051…) = 17.5420837… → `17.54`.

Çıktı:
`{"ok":true,"result":{"table":{"columns":["yuk","P_kW","pf","Qc_kVAr"],"rows":[["M1","100","0.8","42.13"],["M2","40","0.6","40.19"],["M3","75.5","0.95","0.00"],["M4","0.3","0.8","0.13"],["M5","12.5","0.5","17.54"]]}}}`, çıkış 0.

Örnek 2 (hedef sütundan, `decimals` 2; tam yarı, pf = 1 ve P = 0 durumları; denetlenmeyen boş hücre):

Girdi:
`{"table":{"columns":["hat","P","pf1","pf2","not"],"rows":[["H1","250","0.7","1",""],["H2","0.3","0.8","1","x"],["H3","1200","0.72","0.96",""],["H4","75.5","0.85","0.85",""],["H5","0","0.5","0.9",""],["H6","10","1","1",""]]},"power_column":"P","pf_current_column":"pf1","pf_target":{"column":"pf2"},"output_column":"Qc","decimals":2}`

Hesap:
- H1: tan φ1 = √0.51/0.7 = 1.0202040612…; tan φ2 = 0; 250 × 1.0202040612… = 255.0510153… → `255.05`.
- H2: tan φ1 = 0.75 (kesin); 0.3 × 0.75 = 0.225, tam yarı → `half_up` ile `0.23` (yarımda çift kuralı `0.22` verirdi; bu yanlıştır).
- H3: tan φ1 = √0.4816/0.72 = 0.9638528651…; tan φ2 = √0.0784/0.96 = 0.28/0.96 = 0.2916666…; 1200 × 0.6721861984… = 806.6234381… → `806.62`.
- H4: pf1 = pf2 → `0.00`. H5: P = 0 → `0.00`. H6: pf1 = pf2 = 1, a = 0, tan φ = 0 → `0.00`.

Çıktı:
`{"ok":true,"result":{"table":{"columns":["hat","P","pf1","pf2","not","Qc"],"rows":[["H1","250","0.7","1","","255.05"],["H2","0.3","0.8","1","x","0.23"],["H3","1200","0.72","0.96","","806.62"],["H4","75.5","0.85","0.85","","0.00"],["H5","0","0.5","0.9","","0.00"],["H6","10","1","1","","0.00"]]}}}`, çıkış 0.

Örnek 3 (satırsız): Örnek 1'de `"rows":[]` → `{"ok":true,"result":{"table":{"columns":["yuk","P_kW","pf","Qc_kVAr"],"rows":[]}}}`, çıkış 0.

Örnek 4 (geçersiz; her biri `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2). Örnek 1'den tek değişiklikle:
- M1'in pf hücresi `"0.97"` (pf2 = 0.95 < pf1), `"0"`, `"1.2"`, `"80"`, `""` ya da `"0,8"`; M1'in P hücresi `"-100"`.
- `"pf_target":{"constant":"0"}`, `"pf_target":{"constant":"1.05"}`, `"pf_target":{"constant":0.95}` (JSON sayısı), `"pf_target":{"column":"pf2","constant":"0.95"}` (iki alan), `"pf_target":{"column":"yok"}` (tabloda yok).
- `"output_column":"pf"` (tabloda var); `"pf_current_column":"P_kW"` (`power_column` ile aynı); `"decimals":9`; `decimals` alanı yok.
