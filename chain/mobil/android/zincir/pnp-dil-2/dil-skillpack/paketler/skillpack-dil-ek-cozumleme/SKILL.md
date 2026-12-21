---
name: skillpack-dil-ek-cozumleme
description: "Türkçe bir sözcüğün eklerini tek tek ayırıp adlandırır: çoğul, iyelik, hâl; fiilde olumsuzluk, zaman, kişi, mastar (evlerimizde -> ev + ler çoğul + imiz iyelik_1c + de bulunma). Kök Leibniz dil hafızasında olmalı. Paket çağırmaz; bir sözcüğün eklerini bilmek gerektiğinde seçilir."
---

# skillpack-dil-ek-cozumleme

## Görev

Türkçe bir sözcüğün eklerini tek tek adlandırır. Tek işi budur.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

- `dil`: yalnız `tr`.
- `sozcuk`: tek sözcük; Türkçe küçük harf kuralıyla küçültülür (I -> ı, İ -> i).
- `durum`: `kesin` ya da `bilmiyorum`. `kesin` ise `kok` (fiilde mastarsız gövde), `ekler` ([{`ek`: sözcükteki biçimi, `ad`}], soldan sağa) ve çözümleme birden çoksa `diger_cozumlemeler`. `bilmiyorum` ise `neden`: `harf-disi`, `unlu-yok`, `kok-hafizada-yok`.
- Adlar: `cogul`, `iyelik_1t`..`iyelik_3c`, `belirtme`, `yonelme`, `bulunma`, `ayrilma`, `tamlayan`, `vasita`, `olumsuz`, `simdiki`, `gecmis`, `gelecek`, `genis`, `ogrenilen_gecmis`, `kisi_1t`..`kisi_3c`, `mastar`.

## Kural

Ekler sözcüğün sonundan başlayarak ortak Türkçe ek tablosuyla ayrılır (ad: çoğul, iyelik, hâl; fiil: olumsuz, zaman, kişi ya da mastar). Bir çözümleme, kök tabloyla yeniden çekildiğinde sözcüğün kendisi çıkıyorsa geçerlidir; yumuşama (kitab-ı), daralma (gel-mi-yor), kaynaştırma (su-yu, kedi-si-nde) tablodadır. Kök hafızadaki tr sözcüklerinde (fiil mastarsız gövde) olmalıdır.

Seçim: en uzun kök. Aynı kökle birden çok çözümleme varsa en çok ek ayrılan, eşitlikte tablo sırasında önce gelen `ekler`de; ötekiler `diger_cozumlemeler`de (kitabı: belirtme ya da iyelik_3t; tahmin yok, ikisi de verilir).

Eksiz biçimbirim `ek: ""` ile yazılır: 3. tekil kişi (geldi: kisi_3t ""), olumsuz geniş 1t/1c'de geniş eki (gel-me-m: genis ""). Daralan ünlü önceki parçada kalır (gel-mi-yor: olumsuz "mi", simdiki "yor"). Kesme işaretli sözcükte (Ankara'da) kök kesmeden önceki kısımdır, yumuşama yoktur.

## Hafıza

`assets/diller/<dil>.json (dil başına ayrı küme)` (Leibniz biçimi). Kök hafızada yoksa paket tahmin etmez, ekleme yapmaz: `bilmiyorum`.

## Sınırlar

- Yalnız listedeki çekim ekleri; yapım ekleri, ek-eylem (-DIr, -(y)DI, -(y)sA), -ki, emir, istek, koşul, sıfat-fiil, zarf-fiil, -mAlI çözümlenmez.
- Ünlü düşmesi (ağzı), ünsüz ikizleşmesi (hakkı), kalın ünlülü yabancı köklerde ince ek (saati), tek heceli yumuşayanlar (rengi) ve çok heceli yumuşamayanlar (sepeti) tabloda yoktur.
- Çok anlamlılık anlamdan çözülmez; yalnız biçimce olası çözümlemeler listelenir.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı, `tr` dışı dil), `INTERNAL_ERROR`.
