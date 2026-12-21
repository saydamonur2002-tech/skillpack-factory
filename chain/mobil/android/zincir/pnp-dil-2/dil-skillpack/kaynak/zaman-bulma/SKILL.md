---
name: skillpack-dil-zaman-bulma
description: "Bir tümcenin yükleminin zamanını söyler: tr son sözcüğün ekinden (-(I)yor şimdiki, -DI geçmiş, -mIş öğrenilen geçmiş, -(y)AcAk gelecek, -Ar/-Ir/-r geniş, -mAlI gereklilik; ad yüklem zamansız); en will/shall, am/is/are + -ing, was/were + -ing, geçmiş biçim. Zamanı veren işareti de verir. Paket çağırmaz; yüklemin zamanını bilmek gerektiğinde seçilir."
---

# skillpack-dil-zaman-bulma

## Görev

Yüklemin zamanını söyler. Tek işi budur.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

- `dil`: `tr` ya da `en`.
- `tumce`: tek tümce. Sözcükler boşlukla ayrılır, baş/son noktalaması atılır; tr Türkçe küçük harf kuralıyla, en küçük harfe çevrilir.
- `durum`: `kesin` ya da `bilmiyorum`. `kesin` ise `zaman` ve `isaret`. `bilmiyorum` ise `neden`: `sozcuk-yok`, `yuklem-cozulemedi`, `birden-cok-zaman`.
- tr zamanlar: `simdiki`, `gecmis`, `ogrenilen_gecmis`, `gelecek`, `genis`, `gereklilik`, `zamansiz_ad_yuklem`. en: `gelecek`, `simdiki`, `gecmis_surekli`, `gecmis`, `genis`.

## Kural (tr)

Yüklem = son sözcük; (olumsuz) + zaman + kişi olarak ortak Türkçe ek tablosuyla çözülür. `isaret` zaman ekinin sözcükteki biçimidir (-iyor, -eceğ, -muş, -malı, -ir; daralmada -yor). Sıra:

1. Sözcük hafızada ad/sıfat -> `zamansiz_ad_yuklem`, `eksiz`.
2. Gövdesi hafızadaki fiil olan çözüm -> onun zamanı.
3. -DIr ile bitiyorsa, -DIr'den önceki kısım fiil olarak çözülürse onun zamanı (gelmiştir -> ogrenilen_gecmis); çözülmezse `zamansiz_ad_yuklem`, işaret -dir/-tır ...
4. Herhangi bir gövdeyle çözüm; en kısa gövdeli (en çok ek ayıran) çözümler alınır.
5. Kökü hafızada ad/sıfat olan ad çekimi (evde) -> `zamansiz_ad_yuklem`, `eksiz`.
6. Hiçbiri tutmazsa `bilmiyorum` (`yuklem-cozulemedi`). Seçilen çözümler farklı zaman veriyorsa `bilmiyorum` (`birden-cok-zaman`).

## Kural (en)

Sıra: will, shall, won't ya da 'll -> `gelecek`; was/were + -ing -> `gecmis_surekli`; am/is/are ('m, 're, 's) + -ing -> `simdiki` (be ile -ing arasında en çok bir sözcük; -ing sözcüğü en az 5 harf); hafızadaki geçmiş biçim (yalın biçimden farklıysa; read sayılmaz), was/were/did/had ya da -ed (en az 4 harf, -eed değil) -> `gecmis`; öteki -> `genis`, `varsayilan`.

## Hafıza

`assets/diller/<dil>.json (dil başına ayrı küme)` (tr sözcükleri ve fiil gövdeleri; en_fiil_bicimleri). Hafızaya ekleme yapılmaz.

## Sınırlar

- tr: ek-eylemin geçmişi/rivayeti (öğretmendi, evdeymiş), koşul, istek, emir çözülmez; "değil" yüklemli tümce çözülmez. Gövdesi hafızada olmayan ve -Ar/-Ir ile biten ad (şeker, yazar) geniş zaman sayılabilir; hafızada olmayan d/t ile biten gövdenin geniş zamanı (eğitir) -DIr sanılıp ad yüklem çıkar.
- en: "is a king" gibi -ing'li ad, "need", "hundred" gibi -ed ile biten sözcükler yanıltabilir; hafızada olmayan düzensiz geçmiş biçim (ran) genis çıkar.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı, `tr`/`en` dışı dil), `INTERNAL_ERROR`.
