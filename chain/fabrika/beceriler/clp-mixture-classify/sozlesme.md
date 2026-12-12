# clp-mixture-classify 0.1.0 sözleşmesi

Görev: bileşen derişimleri ve bileşenlerin deri aşındırma/tahriş sınıflarından, toplama (additivity) yöntemiyle karışım başına deri aşındırma/tahriş sınıfını hesaplar. Kaynak: Avrupa Parlamentosu ve Konseyi'nin 1272/2008 sayılı (AT) Tüzüğü (CLP), Ek I, Kısım 3.2.3.3 (3.2.3.3.1 ilgili bileşenler ve %1 kesme değeri, 3.2.3.3.2 toplama ve 10 ağırlık katsayısı, Tablo 3.2.3 genel derişim sınırları), EUR-Lex'teki güncel konsolide metin; AB mevzuat metni 2011/833/AB Komisyon Kararı uyarınca serbestçe yeniden kullanılabilir. Kod alınmamıştır; yalnız tanım ve formül.

**Uyarı (bağlayıcı not): Bu beceri bir hesap yardımcısıdır; CLP Madde 9 ve Ek I'e göre yapılması gereken resmî sınıflandırmanın, güvenlik bilgi formunun ya da etiket kararının yerine geçmez. Sonuç yalnız aşağıdaki dar kapsam için geçerlidir.**

Girdi: `{"table": ortak tablo, "mixture_column": ad, "concentration_column": ad, "class_column": ad, "apply_cutoff": true | false}`; beş alanın hepsi zorunlu, başka alan yok. Üç sütun adı birbirinden farklıdır.

## Kapsam

- Yalnız deri aşındırma/tahriş zararlılık sınıfı (Skin Corr. 1 / Skin Irrit. 2) ve yalnız Tablo 3.2.3 toplama kuralı.
- Kapsam dışı (beceri bunları uygulamaz ve denetlemez): karışımın kendi test verisi (3.2.3.1), köprüleme ilkeleri (3.2.3.2), pH ile sınıflandırma (pH ≤ 2 ya da ≥ 11,5), toplamanın uygulanmadığı bileşenler ve Tablo 3.2.4 (asitler, bazlar, inorganik tuzlar, aldehitler, fenoller, yüzey aktif maddeler vb.), Ek VI ya da Madde 10 özel derişim sınırları (SCL) ve 3.2.3.3.5–3.2.3.3.6 verisi, Skin Corr. 1'in 1A/1B/1C alt kategorisine ayrılması (Tablo 3.2.3 notu), ciddi göz hasarı/göz tahrişi (3.3) dahil öbür bütün zararlılık sınıfları, EUH ifadeleri, etiket öğelerinin geri kalanı. Bu durumlardan biri olan karışımda sonuç bağlayıcı değildir; beceri bunu algılamaz.
- Derişim birimi yüzdedir (katı, sıvı, toz, sis ve buharda w/w, gazda v/v); beceri birim dönüştürmez ve ikisini ayırt etmez.

## Girdi değerleri

- Bir satır = bir karışımdaki bir bileşen. Aynı bileşen birden çok satıra bölünmemelidir; beceri bileşen adını okumaz, satırları birleştirmez, her satırı ayrı bileşen sayar (kesme değeri de satır başına uygulanır).
- Karışım hücresi: boş olmayan JSON metni; `""` geçersizdir. Eşitlik birebir dizgi eşitliğidir (kırpma yok, harf duyarlı): `K1`, `k1`, `K1 ` üç ayrı karışımdır; yalnız boşluktan oluşan değer (`" "`) geçerli bir karışım adıdır.
- Derişim hücresi: ondalık metin, 0 ≤ c ≤ 100 (`0`, `-0` ve `100` geçerli; `100.01`, `-1` geçersiz).
- Karışım başına bütün satırların derişim toplamı (sınıfsız ve kesme altındaki satırlar dahil) ≤ 100 olmalıdır; aşarsa girdi geçersizdir. Toplamın 100'den küçük olması serbesttir (yalnız ilgili bileşenler listelenebilir).
- Sınıf hücresi tam olarak şu altı metinden biridir, birebir ve harf duyarlı: `Skin Corr. 1`, `Skin Corr. 1A`, `Skin Corr. 1B`, `Skin Corr. 1C`, `Skin Irrit. 2`, `""`. `""` bileşenin deri aşındırma/tahriş sınıfı olmadığı anlamına gelir. `skin corr. 1B`, `Skin Corr.1B`, `Skin Corr. 1B ` (sondaki boşluk), `" "`, `Skin Irrit. 3`, `H314`, `Eye Dam. 1` geçersizdir. Bileşenin başka sınıfları bu sütuna yazılmaz.
- `apply_cutoff` JSON mantıksal değeridir (`"true"`, `1`, `null` geçersiz) ve satır olmasa da doğrulanır.

## Hesap (karışım başına, kesin; kayan nokta yok)

- Toplamaya giren satırlar: `apply_cutoff` true ise yalnız c ≥ 1 olan satırlar (3.2.3.3.1; c = 1 girer, c = 0.99999999 girmez); false ise bütün satırlar. 3.2.3.3.1'deki "%1'in altında da ilgili sayılabilir" karinesi kullanıcı yargısıdır; muhafazakâr hesap için `apply_cutoff` false verilir.
- S1 = toplamaya giren satırlardan sınıfı `Skin Corr. 1`, `1A`, `1B` ya da `1C` olanların derişim toplamı.
- S2 = toplamaya giren satırlardan sınıfı `Skin Irrit. 2` olanların derişim toplamı.
- W = 10 × S1 + S2.
- Karar (sırayla, ilk tutan): S1 ≥ 5 → `Skin Corr. 1`, `H314`; değilse W ≥ 10 → `Skin Irrit. 2`, `H315`; değilse `not classified`, `-`. Bu sıra Tablo 3.2.3'ün üç satırıyla aynıdır (1 ≤ S1 < 5 ve S2 ≥ 10 koşulları W ≥ 10 içinde kalır). Sınırlar dahildir (≥).
- Yazım: S1, S2 ve W kesin değerdir ve en kısa biçimde yazılır: sondaki kesir sıfırları ve boş kalan nokta atılır (`4.0`→`4`, `2.50`+`2.50`→`5`), üs gösterimi yok, `-0` yazılmaz (sıfır `0`). Yuvarlama yoktur. Değerler sınırlıdır (S1, S2 ≤ 100, W ≤ 1000), 32 tam basamak sınırına ulaşılamaz.

## Çıkış

- Başarı: `{"ok":true,"result":{"table": çıkış tablosu}}`, çıkış 0.
- Çıkış yeni tablodur. Sütunlar sırasıyla: `mixture_column` (girdideki adıyla), `sum_skin_corr_1`, `sum_skin_irrit_2`, `weighted_sum`, `classification`, `hazard_statement`. Satır başına bir karışım; karışımlar tabloda ilk görüldükleri sırayla. Karışım hücresi aynen yazılır.
- `mixture_column` bu beş sabit addan biriyse girdi geçersizdir. Sabit adların girdi tablosunda başka bir sütun olarak bulunması sorun değildir.
- Satırsız tablo: altı sütunlu satırsız sonuç (`"rows": []`).

## Ortak kurallar

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir. Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı; yalnız boşluktan oluşan ad geçerlidir ve olduğu gibi eşlenir. Adı geçen üç sütun tabloda vardır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Derişimde `""`, yalnız boşluklu ya da başı/sonu boşluklu hücre, `+5`, `.5`, `5.`, `5,5`, `1e1`, `5%` desene uymaz ve geçersizdir.
- Adı geçmeyen sütunların hücreleri (ör. bileşen adı, CAS no) denetlenmez (boş olabilir) ve çıkışa taşınmaz.
- Yinelenen JSON anahtarı §5.2 gereği `INVALID_JSON`'dur; yinelenen sütun adı geçersizdir. Yinelenen karışım anahtarı geçerlidir: aynı karışımın satırları tablo içinde dağınık olsa da tek grupta toplanır.
- Adı geçen sütunlarda kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örnek 1 (kesme uygulanır):

Girdi: `{"table":{"columns":["karisim","bilesen","yuzde","sinif"],"rows":[["K1","Asit A","3","Skin Corr. 1B"],["K1","Yüzey aktif","4.0","Skin Irrit. 2"],["K1","Katkı","0.5","Skin Corr. 1A"],["K1","Su","60",""],["K2","Baz B","2.5","Skin Corr. 1A"],["K2","Baz C","2.50","Skin Corr. 1C"],["K3","Asit D","0.8","Skin Corr. 1"],["K3","Çözücü","9.99","Skin Irrit. 2"]]},"mixture_column":"karisim","concentration_column":"yuzde","class_column":"sinif","apply_cutoff":true}`

Hesap: K1: 0.5 < 1 düşer; S1 = 3, S2 = 4, W = 30 + 4 = 34; S1 < 5, W ≥ 10 → `Skin Irrit. 2`. K2: S1 = 2.5 + 2.50 = 5 ≥ 5 → `Skin Corr. 1`; S2 = 0, W = 50. K3: 0.8 düşer; S1 = 0, S2 = 9.99, W = 9.99 < 10 → `not classified`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["karisim","sum_skin_corr_1","sum_skin_irrit_2","weighted_sum","classification","hazard_statement"],"rows":[["K1","3","4","34","Skin Irrit. 2","H315"],["K2","5","0","50","Skin Corr. 1","H314"],["K3","0","9.99","9.99","not classified","-"]]}}}`

Örnek 2 (aynı bileşenler, kesme yok; sınırda karışım K4):

Girdi: Örnek 1'in tablosuna `["K4","Asit E","1","Skin Corr. 1B"]` ve `["K4","Su","99",""]` satırları sona eklenmiş, `"apply_cutoff":false`.

Hesap: K1: S1 = 3 + 0.5 = 3.5, S2 = 4, W = 35 + 4 = 39 → `Skin Irrit. 2`. K2: değişmez. K3: S1 = 0.8, S2 = 9.99, W = 8 + 9.99 = 17.99 ≥ 10 → `Skin Irrit. 2` (kesme kalkınca sınıf değişir). K4: toplam derişim tam 100 (geçerli); S1 = 1, S2 = 0, W = 10 ≥ 10 → `Skin Irrit. 2` (sınır dahil).

Çıktı: `{"ok":true,"result":{"table":{"columns":["karisim","sum_skin_corr_1","sum_skin_irrit_2","weighted_sum","classification","hazard_statement"],"rows":[["K1","3.5","4","39","Skin Irrit. 2","H315"],["K2","5","0","50","Skin Corr. 1","H314"],["K3","0.8","9.99","17.99","Skin Irrit. 2","H315"],["K4","1","0","10","Skin Irrit. 2","H315"]]}}}`

Örnek 3 (geçersiz): Örnek 1'de bir sınıf hücresi `"skin corr. 1B"`, ya da bir derişim `"100.5"`, ya da K1'e `["K1","Dolgu","40",""]` eklenip K1 toplamı 107.5 olursa, ya da `"apply_cutoff":"true"` verilirse çıktı `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
