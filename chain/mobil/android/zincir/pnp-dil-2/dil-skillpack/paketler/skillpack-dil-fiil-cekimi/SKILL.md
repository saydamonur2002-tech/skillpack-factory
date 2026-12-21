---
name: skillpack-dil-fiil-cekimi
description: "Bir fiili kişiye ve zamana göre çeker (geniş, şimdiki, geçmiş, gelecek; olumlu ya da olumsuz). tr: gitmek, şimdiki, 1t -> gidiyorum; en: go, geniş, 3t -> he goes. Paket çağırmaz; bir fiilin çekimli biçimi gerektiğinde seçilir."
---

# skillpack-dil-fiil-cekimi

## Görev

Fiili kişiye ve zamana göre çeker. Tek işi budur.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

- `dil`: `tr` ya da `en`.
- `fiil`: tr mastar (`gelmek`; Türkçe küçük harf kuralıyla), en yalın biçim (`go`).
- `zaman`: `genis`, `simdiki`, `gecmis`, `gelecek`. `kisi`: `1t`, `2t`, `3t`, `1c`, `2c`, `3c`. `olumsuz`: `true` ya da `false`.
- `durum`: `kesin` ya da `bilmiyorum`. `kesin` ise `cekim`. `bilmiyorum` ise `neden`: `harf-disi`, `unlu-yok`, `fiil-hafizada-yok`.
- tr fiil -mak/-mek ile bitmiyorsa `INVALID_INPUT`. Bitiyorsa kural uygulanır; **tr fiilin hafızada olması gerekmez**. en fiil hafızada (tur_fiil) olmalıdır.

## Kural (tr)

Gövde = mastarsız (gelmek -> gel). Ortak Türkçe ek tablosu:

- Şimdiki -(I)yor: gövde a/e ile bitiyorsa ünlü daralır (anla -> anlıyor, ye -> yiyor); ünsüzle bitiyorsa bağlantı ünlüsü (gel -> geliyor).
- Geçmiş -DI (gitti, geldi). Gelecek -(y)AcAk; kişi ekinden önce k -> ğ (geleceğim); ye/de -> yi/di (yiyecek).
- Geniş: ünlüyle biten gövde -r (okur); tek heceli -Ar (gider, sever); çok heceli -Ir (konuşur, gönderir); "et" bileşikleri "et" gibi -Ar (kaydeder).
- Geniş zamanda -Ir alan 13 tek heceli gövde: al, bil, bul, dur, gel, gör, kal, ol, öl, san, var, ver, vur.
- Olumsuz -mA (gelmedi, gelmiyor, gelmeyecek); geniş olumsuz -mAz (gelmez, gelmezsin), 1t -mAm (gelmem), 1c -mAyIz (gelmeyiz).
- Kişi: -DI'den sonra -m, -n, -, -k, -nIz, -lAr; ötekilerde -(y)Im, -sIn, -, -(y)Iz, -sInIz, -lAr.
- Fiilde yumuşama yalnız git, tat, güt, dit, et ve et bileşiklerinde (gidiyor, ediyor, kaydediyor).
- Birden çok sözcüklü fiilde son sözcük çekilir (nefret etmek -> nefret ediyorum).

## Kural (en)

Zamir + biçim: I, you, he, we, you, they (3t için "he").
- genis: go / he goes; olumsuz do not go / he does not go.
- gecmis: hafızadaki geçmiş biçim (went); olumsuz did not go.
- simdiki: am / is / are + -ing; olumsuz am not / is not / are not + -ing.
- gelecek: will go; olumsuz will not go.
Biçimler hafızadaki en_fiil_bicimleri'nden; yalın biçimi girdiyle aynı değilse (talk -> konusmak -> speak) düzenli kural: +s (+es, -ies), +ed (+d, -ied, ikizleşme: stopped), +ing (e düşer, ikizleşme).

## Hafıza

`assets/diller/<dil>.json (dil başına ayrı küme)` (Leibniz biçimi). en fiil hafızada yoksa paket tahmin etmez, ekleme yapmaz: `bilmiyorum`.

## Sınırlar

- tr: yalnız dört zaman ve olumsuzluk; -mIş, -mAlI, koşul, istek, emir, ek-eylem ve bileşik zamanlar yok. Bitişik yazılan et bileşiklerinden yalnız şunlar "et" gibi çekilir: kaydet, kaybet, seyret, affet, reddet, hallet, hisset, emret, sabret, zannet, terket; ayrı yazılanlar (nefret et) her zaman. Mastarın ünlü uyumu denetlenmez.
- en: kısaltma (don't, I'm) üretilmez; düzensiz fiil biçimleri yalnız hafızadakiler; 3t için yalnız "he".

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı; tr fiil -mak/-mek ile bitmiyor), `INTERNAL_ERROR`.
