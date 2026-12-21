---
name: skillpack-dil-oyun
description: "wittgenstein=>terim basit örnekler ile aktarılır/dilin bir çok kullaım biçim amaclanır.yani kavram tümceye göre ayrı işleve yönelir/buna dilin oyunu denir.dil herseyi söylemez.aktarılan işi oyunlastırır."
---

# skillpack-dil-oyun

## Görev

Wittgenstein yuvası. Usta'nın kuralı (19 Ara 2026, kendi sözleri, aynen):

> wittgenstein=>terim basit örnekler ile aktarılır/dilin bir çok kullaım biçim amaclanır.yani kavram tümceye göre ayrı işleve yönelir/buna dilin oyunu denir.dil herseyi söylemez.aktarılan işi oyunlastırır.

Temel kural: "anlam+işlev=>içerik temel kural"

Küme: "ve son bir set=>basit küme mimarisi=>yani dili ayrı kümelere koy.=>"

Katmanlar: "yapı=>wittgenstein=yapı/weisgerber=>anlam/heidegger=>özne-nesne ilşkisi yapabilir misin"

Yuva karar vermez; kendi parçasını tek vektöre koyar. Kararı dil arayüzü verir.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)
- `dil`: `tr` ya da `en`. `tumce`: metin.

## Kodun yaptığı

1. Tümce türü (soru, emir, bildirme, ünlem) skillpack-dil-tumce-turu 0.2.0 kodunun aynısıyla bulunur; o kodun sırası ve işaretleri değişmedi.
2. Her sözcüğün kavramı dil kümesinden (assets/diller/<dil>.json) bulunur: önce sözcüğün kendisi, tr'de sonra ortak ek tablosuyla kök + ek çözümlemesi (ad kökü ya da fiil gövdesi hafızada olmalı). Durak sözcükler atlanır.
3. Kavramın türü kümedeki `tur_ad`, `tur_fiil` ya da `tur_sifat` etiketidir. Kavramın bu tümcedeki işlevi `assets/oyun.json` tablosundan okunur: tümce türü x kavram türü.
4. Kavramı ya da türü bulunamayan sözcük `bilinmeyen` listesine girer; işlev uydurulmaz.

## Kapsam kimlikleri

- input_partitions: bildirme, emir, soru, unlem. known_edge_cases: bilinmeyen-sozcuk, sozcuk-yok. boundaries: cagri (boş metin).

## Kullanım

Geçerli çağrı (vektör `dosyayi-sil`):

```sh
printf '%s' '{"dil": "tr", "tumce": "Dosyayı sil."}' | python3 -B tool/main.py; echo "çıkış $?"
```

Çıktı: `{"ok":true,"result":{"durum":"kesin","isaret":"emir-govde","oyun":[{"islev":"buyrugun-konusu","kavram":"dosya","sozcuk":"dosyayı"},{"islev":"buyrulan-is","kavram":"silmek","sozcuk":"sil"}],"tur":"emir"}}`, çıkış 0.

Geçersiz çağrı (vektör `dil-fr`): `{"dil": "fr", "tumce": "Viens ici."}` -> `INVALID_INPUT`, çıkış 2.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı, tr/en dışı dil), `INTERNAL_ERROR`.
