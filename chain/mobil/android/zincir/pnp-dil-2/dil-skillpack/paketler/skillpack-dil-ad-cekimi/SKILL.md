---
name: skillpack-dil-ad-cekimi
description: "Bir ad kökünü verilen eklerle çeker: kökle çoğul, iyelik ve hâl eklerini ünlü uyumu, d/t benzeşmesi, kaynaştırma ve yumuşamayla birleştirir (ev + çoğul + bulunma: evlerde; kitap + belirtme: kitabı). İngilizcede yalnız çoğul. Paket çağırmaz; bir adın çekimli biçimi gerektiğinde seçilir."
---

# skillpack-dil-ad-cekimi

## Görev

Kökle ekleri birleştirip çekimli adı verir. Tek işi budur.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

- `dil`: `tr` ya da `en`.
- `kok`: ad kökü. tr: Türkçe küçük harf kuralıyla (I -> ı, İ -> i); en: küçük harf.
- `ekler`: ek adları, sıra `cogul`, iyelik (`iyelik_1t`..`iyelik_3c`), hâl (`belirtme`, `yonelme`, `bulunma`, `ayrilma`, `tamlayan`, `vasita`); her yuvada en çok bir ek. Sıra bozuksa ya da bir yuvada iki ek varsa `INVALID_INPUT`. Boş liste kökü verir.
- `durum`: `kesin` ya da `bilmiyorum`. `kesin` ise `sozcuk` ve `ekler` ([{`ad`, `ek`}], ekin bu sözcükteki biçimi). `bilmiyorum` ise `neden`: `harf-disi`, `unlu-yok`.

## Kural (tr)

Ortak Türkçe ek tablosu: çoğul -lAr; iyelik -(I)m, -(I)n, -(s)I, -(I)mIz, -(I)nIz, -lArI; hâl -(y)I, -(y)A, -DA, -DAn, -(n)In, -(y)lA.

- Büyük ünlü uyumu: A = a (son ünlü a, ı, o, u) / e. Dört yönlü i: I = ı, i, u, ü (son ünlüye göre).
- d/t benzeşmesi: D, sert ünsüzden (ç f h k p s ş t) sonra t, öteki durumda d (kitapta, evde).
- Kaynaştırma: (y), (n), (s) yalnız ünlüyle biten sözcükten sonra (kediyi, kedinin, kedisi); (I) bağlantı ünlüsü yalnız ünsüzden sonra (evim, kedim). 3. kişi iyelikten sonra hâl n ile gelir (kedisinde, evini). su ve ne her kaynaştırmada y alır (suyu, suyun).
- Çoğul + iyelik_3c: -lAr + -lArI tek -lArI olur (evleri).
- Yumuşama (genelleme): çok heceli ve -p, -ç, -t, -k ile biten ad, ünlüyle başlayan ekten önce yumuşar: p -> b, ç -> c, t -> d, k -> ğ, -nk -> -ng (kitabı, ağacı, ekmeği). Tek heceliler yumuşamaz (topu, saçı, atı).

## Kural (en)

Yalnız `cogul`: +s; s, x, z, ch, sh ile bitende +es; ünsüz + y ile bitende y düşer, +ies. Başka ek `INVALID_INPUT`.

## Yumuşama genellemesinin istisnaları (kod uygulamaz)

- Tek heceli olup yumuşayanlar: renk -> rengi, kap -> kabı, dip -> dibi, çok -> çoğu, uç -> ucu, taç -> tacı, kurt -> kurdu, dert -> derdi, yurt -> yurdu, genç -> genci, gök -> göğü.
- Çok heceli olup yumuşamayanlar: sepet -> sepeti, millet -> milleti, saat -> saati, hukuk -> hukuku, bisiklet -> bisikleti, demokrat -> demokratı.
- Özel adlar kesmeyle ve yumuşamadan yazılır: Ahmet'i, Mehmet'e.

## Sınırlar

- Kalın ünlülü olup ince ek alan yabancı kökler (saate, harfi, kalbi) ve ünlü düşmesi (ağız -> ağzı, burun -> burnu), ünsüz ikizleşmesi (hak -> hakkı) uygulanmaz.
- Özel ad bilgisi kullanılmaz (paket hafıza okumaz): kesme işareti konmaz.
- en: düzensiz çoğul (child -> children, man -> men, knife -> knives) ve -o sonrası -es (potatoes) uygulanmaz.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı; sıra bozuk; en'de cogul dışı ek), `INTERNAL_ERROR`.
