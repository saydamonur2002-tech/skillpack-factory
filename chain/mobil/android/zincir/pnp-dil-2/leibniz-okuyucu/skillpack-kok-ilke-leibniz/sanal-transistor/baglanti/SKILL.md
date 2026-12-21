---
name: baglanti-skillpack
description: Sanal transistörler arasındaki tellerin tablosu, tek kalıp ve kopya sayısı olarak. Yazılı devreyi (giris / t TÜR a b / cikis) tel tablosuna çevirir, 0/1 tablosundan sınama girdileri yapar, NAND'dan toplayıcı devresi kurar. Transistörlerin durumuna dokunmaz. Sanal transistör, tel tablosu, devre.bin sorulduğunda kullan.
---

# Bağlantı skillpack

Bir sanal transistörün iki giriş teli vardır: `a` ve `b`. Bu parça yalnızca hangi telin nereye gittiğini
yazar. Durumu tutmaz, hesaplamaz; onu `transistor` parçası yapar.

## Yazılı devre (`.bag`)

```
giris 6            # 0..5 numaralı transistörler giriştir
t NAND 1 1         # sıradaki numara (6): NAND(1, 1)
cikis 16
```

Türler 4 hücrelik tablodur: NAND, AND, OR, NOR, XOR, XNOR, NOT, BUF ya da `LUTx` (x on altılık, bit `2*b+a`).

## Komutlar (`bag`)

| Komut | İş |
|---|---|
| `bag cevir <devre.bag> <devre.bin> [kopya]` | Yazılı devreyi kalıp olarak tel tablosuna çevirir; `kopya` kez klonlanır (varsayılan 1). |
| `bag tablo <tablo.txt> <girdi.bin> <beklenen.bin>` | `010110 1` satırlarının her biri bir şerit olur. |
| `bag toplayici-tablo <w> <p> <kopya> <şerit> <tohum> ...` | Aynı toplayıcı, `p` bitlik parçalar halinde. Her parça `p+1` tablo hücresi (her birinin `2p+1` teli ve `2^(2p+1)` bitlik tablosu). Tablolar bir kez yazılır, bütün parçalar ve kopyalar paylaşır. Giriş ve çıkış sırası NAND toplayıcıyla aynı. |
| `bag toplayici <w> <kopya> <şerit> <tohum> ...` | `kopya` tane `w` bitlik toplayıcı, yalnız NAND (bit başına 9). Her şeritte ayrı a, b, elde; beklenen = a+b+elde. Tek kopya ve şerit = 2^(2w+1) ise bütün girdiler sırayla. |

## Kalıp ve kopya

`devre.bin` bütün telleri değil, **bir kalıbın** tellerini ve kopya sayısını tutar. Kalıbın içindeki
numaralar 0..M-1'dir. Kopya k'nin j. transistörü `k*M + j`, teli `k*M + a[j]`'dir; bunu transistör
parçası çalışırken hesaplar, tablo açılmaz. Kalıp transistörü başına 9 bayt (tablo 1, `a` 4, `b` 4).
32 bitlik toplayıcı kalıbı 353 transistör: `devre.bin` 3.333 bayt, 28.329 kopya = 10.000.137 transistör.
(0.1'de her tel ayrı yazılıyordu: 93,7 MB. Eski hali `onceki_0.1/`.)
`veri/mux6.bag`: PMLB mux6, 11 NAND (6 giriş + 11 = 17 transistör).

## Tablo hücresi (0.3)

`devre.bin` tablo hücresi içeriyorsa başlığı `SBAG3` olur. Tablo hücresinin `k` teli vardır, değeri
`tablo[Σ tel_m << m]`. 32 bitlik toplayıcı, 8 bitlik 4 parça: kalıp 65 giriş + 36 tablo hücresi = 101,
9 ayrı tablo × 16.384 bayt = 147.456 bayt, `devre.bin` 151.301 bayt. Elde 4 parçadan geçer.
