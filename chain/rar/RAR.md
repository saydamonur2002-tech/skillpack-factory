# RAR ilkesi — temel

Usta (23 Aralık 2026): "RAR ilkesini baz al".

Kaynak: Göktaş, *Kökses Teorisi – Türkçenin Geleceği* (2020), "RAR İLKESİ" (s. 129-130) ve "KELİMENİN ÖLÜ DEĞERİ"
(s. 102-103). Kitabın metni depoya konmadı; aşağıdakiler alıntıdır. Paket, usta onayı, imza üretilmedi.

## İlkenin tümceleri

1. s. 129: "Bütün kelimeleri sayı olmayan BİR'le gösterir ve aralarındaki tek bağıntıyı … "artı" ile işaretleyerek
   şöyle bir denklem önerir: 1+1=1."
2. s. 129: ""Mavi" 1 değerindedir, "kuş" da 1 değerindedir. Yan yana gelmeleri bütünlenmeleri, birleşmeleri
   demektir. "Mavi kuş" şeklinde toplandığında "mavi" maviliğinden kuş da kuşluğundan eksilerek 1'e eşitlenir."
3. s. 103: "RAR ilkesi sonradan belirlenen değere, her birinin biricik anlamlarda olmasını da hesaba katarak her
   birine 1 değerini verir."
4. s. 129: "İki şey bir cümlede yan yana gelmişse birleştirilmişlerdir. Değil şartı ile yan yana gelmişse değillik
   şartı ile birleştirilmişlerdir."
5. s. 130: "Dil mantığı … p, q ve değil'i bütünleyerek 1'e eşitler ve "p, q değildir" şeklinde 1 bütün elde eder."

## Beceri: `rar-butunle`

Parça dizisi → bütün. Her parça 1; bağ tek ve "artı"; bütün 1; "değil" sözü ayırmaz, bütünün parçasıdır; sıra
korunur. Doğru / yanlış, benzerlik, ağırlık hesaplanmaz.

## Temel alınınca ne değişiyor, ne aynı kalıyor

| RAR | Sistemde |
| --- | --- |
| Her parça 1 (tümce 1-3) | Hiçbir söz, kök ya da adım ötekinden ağır değil. Ustanın işleyiş metniyle aynı yönde: "Sıklık yasak", "Öncelik mekanizması → Öncelik yoktur", "Adım 1 = Adım 2 = Adım 3". Sistemde ağırlık zaten yoktu; şimdi dayanağı da yazılı. |
| Tek bağ: yan yana gelme (tümce 1, 4) | Tümce, parçalarının sırayla yan yana gelmesidir. MLM'de bağıntı sıralı dizinin tam eşitliği idi; aynı kalıyor. |
| Bütün 1 (tümce 2) | Ölçü birimi tümcedir. Eğitim adımları tümce başına 1 sayar; uzun tümce kısa tümceden fazla sayılmaz. `mlm-puanla` da iş başına 1 sayıyordu. |
| "Değil" ayırmaz (tümce 4-5) | Olumsuz tümce için doğruluk değeri üretilmez; "değil" bütünün bir parçasıdır. Sistemde olumsuzluğu işleyen bir kural yoktu; RAR bunu parça olarak bırakmayı söylüyor. |

## Bağlanma: Leibniz'in yerine (usta: "Kaldır, bağlanmayı RAR'a taşı")

`rar-baglanir`: istenen parçalar sağlanan bütünün içinde aynı sırayla geçiyorsa bağlanır; arada başka parça
olabilir; yinelenen parça o kadar kez geçmelidir. Parça yalnız tam eşitlikle tanınır.

Kaldırılan: `leibniz-sayi` (asal çarpımı), `leibniz-karsilar` (bölünme VE sıra), 125.809 özellikli asal tablosu.

Neden kaldırılabildi (ölçüm, kaldırmadan önce): dört özellikten kurulabilen dört parçaya kadar bütün dizilerin
116.281 çiftinde ve gerçek sözlerde (`evlerde`, `bana`, `kitabı`, `olmaz`; altı kalıp) Leibniz kararı ile yalnız
"sıra korunur" kararı arasında tek fark çıkmadı. Sıra korunuyorsa istenenin her parçası sağlananda en az o kadar
kez geçer, bu yüzden çarpım zaten böler; bölünme hiçbir kararı değiştirmiyordu.

Değişmeyen: bağlanma kararları, kök ve ek ayırma, kararlı kök. Kaybedilen: bir sözü tek sayıyla gösterme
(hiçbir yerde kullanılmıyordu) ve kalıpta bilinmeyen kökü ayırt etme (bilinmeyen *etiket* hâlâ "bilmiyorum" verir;
bilinmeyen kök yalnızca bağlanmaz).

RAR parçaları değerle ayırt etmez (hepsi 1); parçayı ayıran, parçanın kendisidir (adı). Leibniz bunu asalla
yapıyordu.

## Eğitim verisinde (adım 4)

`python3 egitim/adim4.py`. Adım 3'te kararlı kök dizisi tam çıkan 1.670 tümce bütünlendi.

| | Sayı |
| --- | --- |
| Tümce | 1.781 |
| Bütün (her biri 1) | 1.670 |
| Bütünlenemeyen | 111 |
| Farklı tümce (bütünlenenler içinde) | 1.255 |
| Farklı bütün | 1.238 |
| Aynı bütüne eşitlenen farklı tümce kümesi | 16 |
| "değil" sözü geçen tümce | 0 |

Aynı bütüne eşitlenen 16 küme, yalnız eki farklı tümcelerdir: "Tahminlerin geçerliğini sorgular." ile
"Tahminlerinin geçerliğini sorgular."; "…ilişkileri belirler." ile "…ilişkiyi belirler.". Yani kararlı kök tek tek
sözlerde kaba olsa da (814 kök → 374) tümce düzeyinde dizi hemen hemen ayırt edici: 1.255 farklı tümce 1.238
farklı bütüne iniyor.

## Yazılan kararlar

1. **Sıra.** Kitap "yan yana gelme" der; "mavi kuş" ile "kuş mavi"nin aynı bütün olup olmadığını söylemez.
   Beceri sırayı korur ve iki bütünün eşitliğine karar vermez. Adım 4 dizileri sırasıyla karşılaştırır (ustanın
   işleyiş metni: "Sembol1 + Sembol2 = Anlam1 / Sembol2 + Sembol1 = Anlam2").
2. **Olumsuzluk eki.** İlke "değil" sözünü anlatır; -me/-ma ekini anlatmaz. Ek için bir şey kurulmadı. Veride
   "değil" sözü hiç geçmiyor, bu yüzden 4-5. tümceler bu veriyle sınanmadı.
3. **"Ölü değer".** Kitap değerin söz söylenip bittikten sonra verildiğini söyler (s. 102-105). Sistemde her tümce
   bitmiş metindir; söylenmekte olan söz için bir şey kurulmadı.
4. **RAR'ın açılımı.** Kitap "RAR" adının neyin kısaltması olduğunu bu sayfalarda yazmıyor.

## Kelime işlemci bağlandı: parçalardan bütün (23 Aralık 2026)

Usta: "kelime işlemci bul => paketle => sonra RAR MİMARİSİNİ bagla"; "parcalardan-bütün olusturması … çıktı anlam …
kurallar o 9 sayfalaık mantıksal lm"; "kural kalsın paketle".

| Parça | Ne yapar | Nerede |
| --- | --- | --- |
| `tr-soz-kur` 0.1.0 (Skillpack) | değinge + kökses + kalan + tür + ek etiketleri → söz | `catalog/tr-soz-kur-0.1.0.zip`; tanım `fabrika/beceriler/tr-soz-kur/` |
| `rar-butunle` | sözler → bütün (her söz 1, bağ artı, bütün 1) | `rar/beceriler/rar-butunle/` |
| `rar/zincir.py` `tumce_kur` | ikisini sırayla çağırır; çıktı `anlam` (tümce) | bu dizin |

Dayanılan tümceler (işleyiş metni): "Sembol1 + Sembol2 = Anlam1 / Sembol2 + Sembol1 = Anlam2" (sıra girdideki
sıradır, zincir değiştirmez); "Ana işlemde (toparlama) ⇒ Birleştirilir"; "Girdi ⇒ Komuttur. → Anlam ⇒ Çıktıdır";
bilinmeyende iş yapılmaz (`bilmiyorum`: `kok-yok`, `ek-dizisi-yok`, `cok-bicim`, `arac-yok`).

Kelime işlemcinin kaynağı: GitHub'da 90'lardan kalma, bu işi yapan Türkçe kod aramada çıkmadı (PC-KIMMO için
yalnız lisanssız iki depo; Türkçe iki düzeyli kod olarak 2019 tarihli google-research/turkish-morphology). Kullanılan
kaynak, o dönemin yöntemiyle (iki düzeyli biçimbilim, lexc/xfst) yazılmış TRmorph'tur (MIT, 2011–2015). Dosyaları
pakette değiştirilmeden durur; foma burada olmadığı için ses kuralları Python'a aktarılmıştır.

Sınanan: paketin 18 vektörü gerçek Beceri Çalıştırıcısı'ndan geçti (9'unun beklenenleri kaynağın kendi test
çiftlerinden); paket iki kez kurulunca aynı bayt; `rar/test_zincir.py` 5 sınama. Kaynağın 744 test çiftinin 545'inde
yazılış aynı; kalan 199'un 167'si kaynağın bu sürümdeki sözlüğünde olmayan eski etiketli testler.

Benim kararlarım (usta onayı bekler): paketin adı ve girdi biçimi; ek adlarının TRmorph etiketleri olması (`pl`,
`dat`, `cont`); kararlı kök yapısına uymayan kökün (`su`) `kalan`da verilmesi; tümcede ilk harfin büyümesi ve bitiş
imi; zincirin öge sırası kuralı uygulamaması. Fabrika üreticisi değiştirilmedi; paket `paketle.py` ile kurulur.
Künyede `usta_onayi: pending`; imza ve anahtar üretilmedi.

Yapılmayan: modelin (MLM) ve arayüzün bu zinciri kendiliğinden kullanması. Zincir şu an parçaları dışarıdan alır;
hangi parçaların seçileceğine karar veren bir adım yok.
