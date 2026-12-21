---
name: skillpack-dil-kok-bulma
description: "Türkçe ya da İngilizce bir sözcüğün eklerini sondan ayırıp kökünü verir (kitaplarımızdan -> kitap, gidiyorum -> git, went -> go). Kök Leibniz dil hafızasında olmalı; yoksa bilmiyorum. Paket çağırmaz; bir sözcüğün kökünü bilmek gerektiğinde seçilir."
---

# skillpack-dil-kok-bulma

## Görev

Bir sözcüğün eklerini ayırıp kökünü verir. Tek işi budur.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

- `dil`: `tr` ya da `en`.
- `sozcuk`: tek sözcük. tr: Türkçe küçük harf kuralıyla (I -> ı, İ -> i); en: küçük harfe çevrilir.
- `durum`: `kesin` ya da `bilmiyorum`. `kesin` ise `kok` (fiilde mastarsız gövde: git, ye) ve `ekler` (ayrılan ekler, sözcükteki biçimleriyle, soldan sağa; eksiz biçimbirim yazılmaz). `bilmiyorum` ise `neden`: `harf-disi`, `unlu-yok`, `kok-hafizada-yok`.

## Kural

tr: sözcüğün sonundan başlayarak ekler ayrılır ve aday kökler üretilir. Ekler ortak Türkçe ek tablosundandır (bu paketin `tool/main.py` dosyasında; ad-cekimi, ek-cozumleme, fiil-cekimi, tumce-turu, olumsuzluk, zaman-bulma paketlerinde aynı tablo):

- ad: çoğul -lAr; iyelik -(I)m, -(I)n, -(s)I, -(I)mIz, -(I)nIz, -lArI; hâl -(y)I, -(y)A, -DA, -DAn, -(n)In, -(y)lA (sıra: çoğul, iyelik, hâl).
- fiil: olumsuzluk -mA; zaman -(I)yor, -DI, -mIş, -(y)AcAk, geniş -Ar/-Ir/-r, -mAlI; kişi; mastar -mAk.

Yumuşama (kitab-ı -> kitap, gid-iyor -> git, ekmeğ-i -> ekmek) ve daralma (anlı-yor -> anla, yi-yecek -> ye) geri alınır. Bir ayırma, aday kök tabloyla yeniden çekildiğinde sözcüğün kendisi çıkıyorsa geçerlidir. Aday kök hafızadaki tr sözcüklerinde varsa (fiiller mastarsız gövde olarak: gitmek -> git, yemek -> ye) sonuç kesindir. Birden çok kök çıkarsa en uzun kök; aynı kökün birden çok ayırması varsa en çok ek ayrılan, eşitlikte tablo sırasında önce gelen. Kesme işaretli sözcükte (Ankara'da) kök kesmeden önceki kısımdır ve yumuşama yoktur.

en: -s, -es, -ies -> y, -ed (-ied -> y), -ing ayrılır; -ed/-ing ayrılınca düşen e geri konur (loved -> love), ikizleşen ünsüz teklenir (stopped -> stop). Sonra hafızadaki düzensiz biçimler (en_fiil_bicimleri: went -> go; ekler boş). Kök hafızadaki en sözcüklerinde olmalı.

## Hafıza

`assets/diller/<dil>.json (dil başına ayrı küme)` (Leibniz biçimi). Kök hafızada yoksa paket tahmin etmez, ekleme yapmaz: `bilmiyorum`.

## Sınırlar

- Yalnız çekim ekleri; yapım ekleri (-lIk, -CI, -sIz ...), ek-eylem (-DIr, -(y)DI), koşul, istek, emir (gövde dışında), sıfat-fiil, zarf-fiil ayrılmaz.
- Ünlü düşmesi (ağzı -> ağız, burnu -> burun), ünsüz ikizleşmesi (hakkı -> hak), kalın ünlülü yabancı köklerde ince ek (saati) tabloda yoktur.
- Tek heceli yumuşayan kökler (renk -> rengi, kap -> kabı) ve çok heceli yumuşamayan kökler (sepet -> sepeti) yumuşama genellemesinin istisnasıdır; tabloda yoktur.
- Birden çok sözcüklü hafıza girdileri (nefret etmek) tek sözcük girdisinde bulunamaz.
- en: düzensiz çoğul (children, men) ve hafızada olmayan düzensiz biçimler bilinmez.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı, `tr`/`en` dışı dil), `INTERNAL_ERROR`.
