# Elle hesap: tipik vektör

Metin: "Küçük kedi güzel bir gün geçirdi."
(a) Yazı: tüm harfler Latin (K ü ç ü k ... ç ... i). Adaylar: Latin yazılı 30 dil.
    Ayırt edici harf: ğ ş ı İ ə ß ... hiçbiri yok (ç ve ü tabloda yok) -> her dilde harf = 0.
(b) Sözcük eşleşmesi:
    tr (Türkçe küçültme): küçük, kedi, güzel, bir, gün, geçirdi. Hafıza tr: küçük ✓, kedi ✓, güzel ✓, gün ✓; bir ✗, geçirdi ✗ -> 4.
    az: hafıza az'da yalnız "gün" var -> 1. Öteki 28 Latin dilin sözlüğünde bu sözcüklerin hiçbiri yok -> 0.
Sıralama (sözcük, harf): tr (4,0) > az (1,0) > ötekiler (0,0). İlk dil tek -> kesin, yöntem puan.
Leibniz: küçük -> kucuk 5×37×11 = 2035; kedi -> 2×61×71×73 = 632326; güzel -> guzel 5×53×7×13 = 24115; gün -> gun 2×101 = 202.
Sonuç: dil tr, kanit {sozcuk 4, harf 0}, puanlar [tr(4,0), az(1,0)].

## 0.2.0: dil kümesi asalları (elle)

fr/de/az/ru/zh kümelerinin 18 özelliği eski sırayla 2..61 asallarını alır: tur_ad 2, tur_sifat 3, kutup_arti 5, kutup_eksi 7, duygu_olumlu 11, boyut 13, deger 17, canli 19, hayvan 23, kedi 29, kopek 31, yapi 37, su 41, yemek 43, zaman 47, bilgi 53, kitap 59, ekmek 61.
kedi = 2·19·23·29 = 25346; kopek = 2·19·23·31 = 27094; buyuk = 3·13·5 = 195; iyi = 3·17·5·11 = 2805; ekmek = 2·43·61 = 5246.
fr kümesinde duygu_olumsuz özelliği yok (hiçbir fr kavramı taşımıyor), bu yüzden "bon" (iyi) için karşıt kavram bu kümede olamaz: karsit-yok.
tr ve en kümeleri 44 özelliğin hepsini aynı sırayla taşıdığı için onların asalları ve Leibniz sayıları değişmedi.
