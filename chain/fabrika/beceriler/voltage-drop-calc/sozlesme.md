# voltage-drop-calc 0.1.0 sözleşmesi

Görev: her satırda akım, hat uzunluğu, kesit, iletken iletkenliği, güç faktörü ve sistem tipinden basit formülle gerilim düşümünü volt olarak ve nominal gerilime oranla yüzde olarak hesaplar ve iki yeni sütun olarak en sona ekler. Diğer sütunlar ve satır sırası değişmez. Kaynak: iletken direnci R = L / (κ·S) ve Ohm yasası (ABD Donanması eğitim belgesi NAVEDTRA 14173, NEETS Module 1, iletken direnci ve Ohm yasası; ABD hükümeti belgesi, kamu malı) ile dengeli üç fazlı sistemde hat-hat geriliminin faz geriliminin √3 katı olması bağıntısı (genel alternatif akım devre tanımı). Bu ikisinden türetilen yaklaşık formül ΔU = k·I·L·cosφ / (κ·S) elektrik tesisat el kitaplarında yaygındır; telifli bir standardın (ör. IEC 60364-5-52) tablosu ya da katsayısı kullanılmaz ve kaynak gösterilmez. Kod alınmamıştır; yalnız tanım ve formül.

Zincirdeki yeri (uygulama 016-05): `csv-table-read` → `voltage-drop-calc` → `table-threshold-flag` (ör. yüzde > 3 ya da > 5 işareti) → `table-xlsx-write`. Sınır değerlendirmesi bu becerinin işi değildir.

Girdi: `{"table": ortak tablo, "current_column": ad, "length_column": ad, "section_column": ad, "conductivity": {"column": ad} | {"constant": ondalık metin}, "power_factor": {"column": ad} | {"constant": ondalık metin}, "system": {"column": ad} | {"constant": "1ph" | "3ph"}, "nominal_voltage": {"column": ad} | {"constant": ondalık metin}, "drop_v_column": ad, "drop_percent_column": ad, "v_decimals": 0–8 tam sayı, "percent_decimals": 0–8 tam sayı}`; on iki alanın on ikisi de zorunlu, başka alan yok. Dört kaynak nesnesinin (`conductivity`, `power_factor`, `system`, `nominal_voltage`) her birinde tam olarak bir alan (`column` ya da `constant`) bulunur, başka alan yok.

## Basitleştirme (açıkça)

Beceri yalnız şu basit formülü uygular: **ΔU = k · I · L · cosφ / (κ · S)**, k = 2 (tek faz), k = √3 (üç faz).

- **Hat reaktansı yok sayılır** (X = 0): tam formüldeki X·sinφ terimi hesaba girmez. Bu nedenle sonuç, reaktansın etkili olduğu büyük kesitlerde ve düşük güç faktörlerinde gerçek düşümden küçük çıkabilir; cosφ yalnız direnç teriminin çarpanıdır.
- İletkenlik κ sabittir: iletken sıcaklığının direnç üzerindeki etkisi beceride hesaplanmaz; kullanıcı istediği sıcaklıktaki κ değerini verir (ör. bakır için 56, alüminyum için 35 m/(Ω·mm²) yaygın değerlerdir; beceride gömülü değer yoktur).
- L tek yön hat uzunluğudur. Tek fazda dönüş iletkeni k = 2 ile hesaba girer (gidiş + dönüş). Üç fazda yük dengelidir, nötr akımı yoktur.
- Faz başına tek iletken kabul edilir. Paralel iletkenler, harmonikler, doğru akım sistemleri, kablo seçimi ve izin verilen düşüm sınırı kapsam dışıdır.

## Anlam ve birimler

- Bir satır = bir hat (devre). I: hat akımı, A (`current_column`). L: tek yön hat uzunluğu, m (`length_column`). S: iletken kesiti, mm² (`section_column`). κ: iletkenlik, m/(Ω·mm²) (`conductivity`). cosφ: güç faktörü, 0–1 kesri (`power_factor`). Sistem: `1ph` ya da `3ph` (`system`). Un: nominal gerilim, V (`nominal_voltage`).
- Un tek fazda faz-nötr gerilimidir (ör. 230), üç fazda hat-hat gerilimidir (ör. 400). Üç fazlı formül hat-hat gerilim düşümünü verir; yüzde bu nedenle hat-hat Un'a oranlanır. Beceri bu eşleşmeyi denetleyemez.
- Birim dönüşümü yoktur: birimler yukarıdaki gibi verilmezse sonuç volt olmaz (ör. L km verilirse ΔU 1000 kat küçük çıkar). Bu denetlenemez.

## Girdi değerleri (satır başına ve sabitler)

- I: ondalık metin, I ≥ 0 (`0` geçerlidir ve sonuç 0 verir; eksi akım geçersizdir).
- L: ondalık metin, L ≥ 0 (`0` geçerlidir, sonuç 0).
- S: ondalık metin, S > 0 (`0`, `-0` ve eksi geçersiz).
- κ: ondalık metin, κ > 0.
- cosφ: ondalık metin, 0 < cosφ ≤ 1 (`0`, `-0.8`, `1.01`, `80` geçersiz; `1`, `1.0` geçerlidir). Yüzde değil, kesir olarak verilir.
- Sistem: tam olarak `1ph` ya da `3ph`, birebir dizgi eşitliğiyle (harf duyarlı, kırpma yok). `3PH`, `3ph `, `3`, `3F`, `three`, `""` geçersizdir.
- Un: ondalık metin, Un > 0.
- `constant` değerleri JSON metnidir (`{"constant": 56}` geçersiz) ve satır olmasa da desene ve koşula uyar (`{"constant":"0"}` κ için satır olmasa da geçersizdir; `{"constant":"2ph"}` sistem için geçersizdir).
- `v_decimals` ve `percent_decimals` JSON tam sayısıdır, 0 ≤ değer ≤ 8 (`2.0`, `"2"`, `true`, `9`, `-1` geçersiz); satır olmasa da doğrulanır.

## Hesap (adım adım, belirlenimli)

Ara hesaplar Python `decimal` anlamıyla (General Decimal Arithmetic) şu bağlamda yapılır: `B = Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999)`. "Bağlamda" demek, işlemin sonucunun 50 **anlamlı** basamağa (kesir basamağı değil) yarımda çifte yuvarlanması demektir. Kayan nokta kullanılmaz. Girdi değerleri metinden kesin Decimal olarak alınır. Adımlar ve sırası bağlayıcıdır (sıra değişirse son basamaklar değişebilir):

1. k: `1ph` ise `Decimal(2)` (kesin). `3ph` ise `k = B.sqrt(Decimal(3))` = `1.7320508075688772935274463415058723669428052538104` (50 anlamlı basamak).
2. a1 = `B.multiply(k, I)`; a2 = `B.multiply(a1, L)`; a3 = `B.multiply(a2, cosφ)`.
3. d = `B.multiply(κ, S)`.
4. ΔU = `B.divide(a3, d)`.
5. m = `B.multiply(ΔU, Decimal(100))`; p = `B.divide(m, Un)`. Yüzde, 4. adımın 50 basamaklı ΔU değerinden hesaplanır; yuvarlanmış ΔU'dan **türetilmez**.
6. Son adım (tek yuvarlama): ΔU, `v_decimals` kesir basamağına; p, `percent_decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa) yuvarlanır: `x.quantize(Decimal(1).scaleb(-basamak), rounding=ROUND_HALF_UP, context=C)`, burada C en az 100 anlamlı basamaklı bir bağlamdır (ortak `tablo.py` `BAGLAM`'ı uygundur). Başka adımda `half_up` yoktur; 1–5. adımlar yalnız `B` bağlamının yarımda çift yuvarlamasını kullanır.

- Yazım: iki değer de her zaman tam istenen kesir basamağıyla yazılır (basamak 0 ise nokta yazılmaz: `6.86`, `3`). Değerler ≥ 0'dır; `-0` ya da üs gösterimi (`0E+1`) yazılmaz: sıfır sonuç `0.00` (basamak 2) ya da `0` (basamak 0) yazılır. Birim ve `%` işareti yazılmaz.
- 32 tam basamak sınırı: yuvarlanmış ΔU ya da yüzdenin tam kısmı 32 basamağı aşarsa (≥ 10^32; yuvarlamayla 10^32'ye ulaşma dahil; çok büyük değerde quantize'ın bağlam duyarlığını aşması da dahil) bütün girdi geçersizdir (ör. I ve L `99999999999999999999999999999999`, κ ve S `0.00000001`).
- Yüzde 100'ü aşabilir (ör. çok uzun ince hat); bu geçerlidir, sınır denetimi yapılmaz.

## Çıkış

- Başarı: `{"ok":true,"result":{"table": çıkış tablosu}}`, çıkış 0.
- Sütunlar: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden, ardından `drop_v_column`, ardından `drop_percent_column`. Satır sayısı ve sırası girdiyle aynıdır.
- Satırlar bağımsızdır; anahtar sütunu yoktur: aynı hat adı ya da birebir aynı satır birden çok kez gelirse her biri ayrı ve aynı biçimde hesaplanır, tekilleştirilmez.
- Satırsız tablo: yalnız iki sütun adı eklenir, `rows` boş kalır (sabitler, basamaklar, sütun adlarının tabloda olması ve çıkış adlarının tabloda olmaması yine doğrulanır).

## Ortak kurallar

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir. Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı (`I` ile `i` farklıdır); yalnız boşluktan oluşan ad (`" "`) geçerlidir ve olduğu gibi eşlenir (çıkış adları dahil). Ad alanları boş olmayan JSON metinleridir.
- Sütun olarak verilen bütün adlar (`current_column`, `length_column`, `section_column` ve `column` biçiminde verilen kaynaklar) birbirinden farklıdır ve tabloda vardır. `drop_v_column` ile `drop_percent_column` birbirinden farklıdır ve ikisi de girdi tablosunda yoktur.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Adı geçen sayısal sütunlarda boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre, `+16`, `.5`, `2.`, `2,5`, `1e3`, `16A`, `2.5mm2` geçersizdir.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Yinelenen JSON anahtarı standart §5.2 gereği `INVALID_JSON`'dur; yinelenen sütun adı geçersizdir.
- Adı geçen sütunlarda kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç verilmez.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: gömülü veri ve kayan nokta yoktur; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

√3 = 1.7320508075688772935274463415058723669428052538104 (50 anlamlı basamak).

Örnek 1 (sistem, cosφ ve Un sütundan, κ sabit 56, iki basamak):

Girdi: `{"table":{"columns":["hat","sistem","I","L","S","pf","Un"],"rows":[["A","1ph","16","30","2.5","1","230"],["B","3ph","100","50","25","0.85","400"],["C","3ph","63","120","16","0.9","400"],["D","1ph","0","40","1.5","0.95","230"]]},"current_column":"I","length_column":"L","section_column":"S","conductivity":{"constant":"56"},"power_factor":{"column":"pf"},"system":{"column":"sistem"},"nominal_voltage":{"column":"Un"},"drop_v_column":"dU_V","drop_percent_column":"dU_yuzde","v_decimals":2,"percent_decimals":2}`

Hesap:
- A (tek faz): ΔU = 2·16·30·1 / (56·2.5) = 960/140 = 6.857142857… → `6.86`; yüzde = 6.857142857…·100/230 = 2.981366459… → `2.98`.
- B (üç faz): ΔU = √3·100·50·0.85 / (56·25) = √3·4250/1400 = 5.258011380… → `5.26`; yüzde = 525.8011380…/400 = 1.314502845… → `1.31`.
- C (üç faz): ΔU = √3·63·120·0.9 / (56·16) = √3·6804/896 = 13.152760819… → `13.15`; yüzde = 3.288190204… → `3.29`.
- D: I = 0 → `0.00`, `0.00`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["hat","sistem","I","L","S","pf","Un","dU_V","dU_yuzde"],"rows":[["A","1ph","16","30","2.5","1","230","6.86","2.98"],["B","3ph","100","50","25","0.85","400","5.26","1.31"],["C","3ph","63","120","16","0.9","400","13.15","3.29"],["D","1ph","0","40","1.5","0.95","230","0.00","0.00"]]}}}`, çıkış 0.

Örnek 2 (üç faz sabit, κ sütundan: alüminyum 35 ve bakır 56; yüzde 1 basamak):

Girdi: `{"table":{"columns":["hat","I","L","S","kappa"],"rows":[["Al","32","85.5","10","35"],["Cu","32","85.5","10","56"],["Ana","250","200","95","56"]]},"current_column":"I","length_column":"L","section_column":"S","conductivity":{"column":"kappa"},"power_factor":{"constant":"0.8"},"system":{"constant":"3ph"},"nominal_voltage":{"constant":"400"},"drop_v_column":"dU","drop_percent_column":"yuzde","v_decimals":2,"percent_decimals":1}`

Hesap:
- Al: ΔU = √3·32·85.5·0.8 / (35·10) = √3·2188.8/350 = 10.831750878… → `10.83`; yüzde = 2.707937719… → `2.7`.
- Cu: ΔU = √3·2188.8/560 = 6.769844299… → `6.77`; yüzde = 1.692461074… → `1.7`.
- Ana: ΔU = √3·250·200·0.8 / (56·95) = √3·40000/5320 = 13.022938402… → `13.02`; yüzde = 3.255734600… → `3.3`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["hat","I","L","S","kappa","dU","yuzde"],"rows":[["Al","32","85.5","10","35","10.83","2.7"],["Cu","32","85.5","10","56","6.77","1.7"],["Ana","250","200","95","56","13.02","3.3"]]}}}`, çıkış 0.

Örnek 3 (tek faz sabit, tam yarı `half_up`, L = 0, adı geçmeyen sütunda boş hücre):

Girdi: `{"table":{"columns":["I","L","S","not"],"rows":[["10","7","4",""],["5","0","1.5","x"],["2.5","14","4",""]]},"current_column":"I","length_column":"L","section_column":"S","conductivity":{"constant":"56"},"power_factor":{"constant":"1"},"system":{"constant":"1ph"},"nominal_voltage":{"constant":"250"},"drop_v_column":"dU","drop_percent_column":"yuzde","v_decimals":2,"percent_decimals":1}`

Hesap:
- 1: ΔU = 2·10·7·1 / (56·4) = 140/224 = 0.625, tam yarı → `0.63` (yarımda çift `0.62` verirdi; yanlış); yüzde = 62.5/250 = 0.25, tam yarı → `0.3` (yarımda çift `0.2` verirdi; yanlış).
- 2: L = 0 → `0.00`, `0.0`.
- 3: ΔU = 2·2.5·14 / 224 = 70/224 = 0.3125 → `0.31`; yüzde = 31.25/250 = 0.125 → `0.1`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["I","L","S","not","dU","yuzde"],"rows":[["10","7","4","","0.63","0.3"],["5","0","1.5","x","0.00","0.0"],["2.5","14","4","","0.31","0.1"]]}}}`, çıkış 0.

Örnek 4 (satırsız): Örnek 3'te `"rows":[]` → `{"ok":true,"result":{"table":{"columns":["I","L","S","not","dU","yuzde"],"rows":[]}}}`, çıkış 0.

Örnek 5 (geçersiz; her biri `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2). Örnek 1'den tek değişiklikle:
- Bir `sistem` hücresi `"3PH"`, `"3ph "`, `"3"` ya da `""`; bir `S` hücresi `"0"`, `"-2.5"` ya da `"2,5"`; bir `I` hücresi `"-16"` ya da `"16A"`; bir `pf` hücresi `"0"`, `"1.01"` ya da `"85"`; bir `Un` hücresi `"0"`.
- `"conductivity":{"constant":"0"}`, `"conductivity":{"constant":56}` (JSON sayısı), `"conductivity":{"column":"kappa","constant":"56"}` (iki alan), `"conductivity":{}`; `"system":{"constant":"2ph"}`; `"nominal_voltage":{"column":"V"}` (tabloda yok).
- `"length_column":"I"` (`current_column` ile aynı); `"drop_v_column":"pf"` (tabloda var); `drop_v_column` ile `drop_percent_column` aynı; `"v_decimals":9`; `percent_decimals` alanı yok; fazladan `"reactance"` alanı.
