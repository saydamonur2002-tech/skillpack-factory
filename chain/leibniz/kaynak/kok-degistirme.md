# Kök değiştirme: ben → bana, sen → sana

Usta (23 Aralık 2026) makaleyi verdi: "Bunu kullan".

| Alan | Değer |
| --- | --- |
| Makale | Süleyman Eratalay, "Türkçede Ben ve Sen Zamirlerinin Kök Değiştirmesi Üzerine" |
| Yer | Balıkesir Üniversitesi Sosyal Bilimler Enstitüsü Dergisi, cilt 22, sayı 41, Haziran 2019, s. 37-46 |
| DOI | 10.31795/baunsobed.581712 |

Makalenin PDF'i depoya konmadı (taranmış sayfa, telifi yazarında ve dergide); yalnız aşağıdaki tümceler ve
onlardan çıkan sınamalar alındı. Tümceler makaleden, sayfa numarasıyla, olduğu gibi:

1. s. 37: "Sözcükler, değişmeyen sözcük kökleri ile sınırları belirli eklerin birleşiminden oluşmaktadır."
2. s. 38: "Türkiye Türkçesinde tekil 1. ve 2. kişi zamirlerinin yönelme durumunda *ben* ve *sen* olan zamir
   kökünün yönelme durumu ekiyle birlikte *bana* ve *sana* şekline dönüştüğü görülür."
3. s. 42: "Örneğin Türkiye Türkçesinde bulunma durumu *sanda* değil *sende*'dir."
4. s. 44: "Nitekim zamirin 1. ve 2. çoğul kişisinde de aynı ek kullanıldığı halde kalın sıraya geçiş olmamıştır."
5. s. 45: "…öncelikle kişi zamirlerinin kök değiştirmesinin batı dillerindeki bükünlülük gibi bir özellik sonucu
   olmadığı ortaya çıkmıştır. Bükünlülük özelliğinden dolayı meydana gelen bir değişiklikte … farklı kök
   seslerinin anlam taşıma özelliği kazanması gerekirdi. Türk dili için böyle bir durum söz konusu değildir."

## Mimaride karşılığı

| Makalenin tümcesi | Leibniz mimarisinde |
| --- | --- |
| 1 | Söz = kök + ekler; `leibniz-ayir` bunu ayırır. |
| 2 | `bana` → kök `ben`, ek `dat`, yazılış `ban` + `a`. `sana` → kök `sen`, ek `dat`, yazılış `san` + `a`. |
| 3 | `sende`, `bende` zamir olarak ayrılır; `sanda`, `banda` zamir olarak ayrılmaz. `bene`, `sene` de ayrılmaz. |
| 4 | `bize`, `size` ayrılır (`biz` + `e`); `biza`, `siza` hiç ayrılmaz. |
| 5 | Değişen ses anlam taşımaz: zamir olarak `bana`nın kökü yine `ben`dir ve sayısına `kok:ben` asalı girer; değişmiş yazılış `ban` zamire ayrı bir asal kazandırmaz. `[kok:ben, <dat>]` kalıbı `bana`ya bağlanır, `[kok:sen, <dat>]` bağlanmaz. |

Dikkat: kaynak sözlükte ayrıca `ban` diye bir ad kökü var; bu yüzden `bana` için `ban` + `a` (ad, yönelme)
ayrışımı da çıkar. Ayırıcı ikisini de verir, birini seçmez; makale yalnız zamir ayrışımını doğrular.

Bu davranış makaleden önce de vardı (kural TRmorph'tan aktarılmıştı); makale onu bağımsız bir kaynakla
doğrular. Sınamalar `test_leibniz.py` içindeki `KokDegistirme` sınıfındadır; beklenenler makaleden yazıldı.

Makalenin tarihsel bölümü (Eski Türkçe, Altay dilleri, `-qa` eki, /ŋ/ sesi) mimariye alınmadı: "dil şimdilik
türkçe" ve veri yalnız bugünkü Türkiye Türkçesidir.
