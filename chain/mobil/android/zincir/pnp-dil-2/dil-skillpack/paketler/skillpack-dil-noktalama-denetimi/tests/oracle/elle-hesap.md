# Elle hesap: tipik vektör

Metin (tr): "kedi geldi ,ahmet nerede." Karakter sırası (0'dan):
k0 e1 d2 i3 _4 g5 e6 l7 d8 i9 _10 ,11 a12 h13 m14 e15 t16 _17 n18 e19 r20 e21 d22 e23 .24

- Tümce bölme: tek bitirme işareti 24'teki nokta, ardından metin sonu -> tek tümce [0, 24].
- Kural 5: tümcenin ilk harfi k (0) küçük -> 'k' yerine 'K'.
- Kural 3: 11'deki virgülden önce 10'da boşluk, ondan önce 'i' (boşluk dışı) -> konum 10.
- Kural 4: 11'deki virgülden sonra 12'de harf 'a', sayı ya da kısaltma değil -> konum 11.
- Kural 2: tümcede "nerede" (soru sözcüğü, nere- ile başlar) var; tümce tek nokta ile bitmiş -> konum 24, '.' yerine '?'.
- Kural 1 yok (nokta var); kural 6 yok (yinelenen işaret yok).
Konuma göre sıralı: 0, 10, 11, 24; durum kesin.
