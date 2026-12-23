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

**Leibniz ile ilişkisi.** Leibniz mimarisi parçayı asalla *ayırt eder* (kimlik) ve bağlanmayı bölünmeyle sınar;
RAR parçaya *değer* verir (hepsi 1). İkisi çatışmıyor: Leibniz'de hiçbir karar sayının büyüklüğüne dayanmaz,
yalnız bölünme ve sıraya dayanır. Leibniz'i kaldırmadım; "baz al" Leibniz'in yerine geçsin demekse söyleyin.
Tek fark: Leibniz'de yinelenen özellik asalını bir kez daha çarpar; RAR'da yineleme değeri değiştirmez.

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
