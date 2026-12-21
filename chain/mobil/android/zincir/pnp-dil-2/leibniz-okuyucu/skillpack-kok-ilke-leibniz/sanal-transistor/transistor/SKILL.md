---
name: sanal-transistor-skillpack
description: Her sanal transistör bellekte bir 0/1 hücresidir. Teller bağlantı skillpack'inin tablosundan okunur; her turda bütün transistörler eski durumdan yeni değerini alır, hiçbir hücre değişmeyince durur. Nöron ve model yok; işlemcide C, belirlenimli. Sanal transistör, 0/1 devre, oturma turu sorulduğunda kullan.
---

# Sanal transistör skillpack

Her transistör bir hücredir: değeri 0 ya da 1. İki giriş teli (`a`, `b`) ve 4 hücrelik tablosu vardır:
yeni değer = `tablo[2*b + a]`. NAND tablosu `1,1,1,0`'dır. (Gerçek bir CMOS NAND kapısı 4 fiziksel
transistördür; burada bir hücre bir kapı kadar iş görür.)

Yük bellektedir: durum dizisi ve bağlantının kalıp tel tablosu. İşi işlemci yapar. Kalıp açılmaz:
kopya k'nin j. transistörünün teli çalışırken `k*M + a[j]` diye bulunur.

## Tablo hücresi

`k` telli hücre: yeni değer = `tablo[Σ tel_m << m]`, tablo bağlantı paketinden bir kez yüklenir ve bütün
kopyalar paylaşır. 2 telli hücrelerin yolu değişmedi: devrede tablo hücresi yoksa 0.2'deki döngü çalışır.
Şerit 64 ve 512'de tablo hücresi her şeridin girdisini tek tek toplar (bit bit), bu yüzden orada yavaştır.

## Oturma

Tur tur gider ve turlar **sıralıdır**. Bir turda bütün transistörlerin yeni değeri **eski** durumdan
hesaplanır (iki tampon), sonra tamponlar yer değiştirir. Hiçbir hücrenin değişmediği ilk turda durur.
Bir turun içinde transistörler çekirdeklere bölünür; her çekirdek kendi payını sırayla işler. Sonuç
çekirdek sayısına bağlı değildir (aynı girdi, aynı çıktı özeti).

## Şerit

Bir hücre `şerit` tane bağımsız 0/1 tutabilir: aynı devre şerit tane girdiyle birlikte sınanır.
`şerit 1`: hücre gerçekten 1 bittir (64 transistör bir kelimede). `şerit 64`: hücre bir 64 bitlik kelime.
`şerit 512`: hücre 8 kelime, AVX-512 komutlarıyla işlenir.

## Komut

```
sanal <devre.bin> <girdi.bin> [beklenen.bin] [-c çekirdek] [-p azami_tur]
```

Basar: transistör sayısı, tel tablosu ve durum baytı, tur sayısı, süre, çıkış özeti, beklenenle karşılaştırma.
Durmazsa (döngülü devre salınırsa) `DURMADI` der.
