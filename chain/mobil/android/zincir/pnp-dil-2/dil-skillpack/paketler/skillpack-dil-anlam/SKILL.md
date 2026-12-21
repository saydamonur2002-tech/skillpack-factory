---
name: skillpack-dil-anlam
description: "weisgerber=>dil diıs dünya ile gerçeklik arasında ara dünyadadır.aktarılan tümcenin kavramın anlmaı diger dillere göre degişkenlik gösterir.evrensel bir orm yoktur.baglama (gramere) göre değişir"
---

# skillpack-dil-anlam

## Görev

Weisgerber yuvası. Usta'nın kuralı (19 Ara 2026, kendi sözleri, aynen):

> weisgerber=>dil diıs dünya ile gerçeklik arasında ara dünyadadır.aktarılan tümcenin kavramın anlmaı diger dillere göre degişkenlik gösterir.evrensel bir orm yoktur.baglama (gramere) göre değişir

Temel kural: "anlam+işlev=>içerik temel kural"

Küme: "ve son bir set=>basit küme mimarisi=>yani dili ayrı kümelere koy.=>"

Katmanlar: "yapı=>wittgenstein=yapı/weisgerber=>anlam/heidegger=>özne-nesne ilşkisi yapabilir misin"

Yuva karar vermez; kendi parçasını tek vektöre koyar. Kararı dil arayüzü verir.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)
- `dil`: `tr` ya da `en`. `metin`: metin.

## Kodun yaptığı

1. Sözcükler küçültülür (tr: I -> ı, İ -> i), noktalama atılır, durak sözcükler atlanır.
2. Kavram dil kümesinden (assets/diller/<dil>.json), tr'de kök + ek çözümlemesiyle; kavramın özellikleri kümedeki `tur_*` dışı etiketleridir.
3. Alanlar `assets/alanlar.json`'dan: sözcüğün MASSIVE'de geçtiği senaryolar (yüzey biçimiyle).
4. Yön: en çok sözcüğün paylaştığı alan(lar). Eşitlikte hepsi verilir; paket seçmez.
5. Nesne verilmez. Ne kavramı ne alanı olan sözcük `bilinmeyen`; hiçbir sözcüğün anlamı yoksa `bilmiyorum`.

## Kapsam kimlikleri

- input_partitions: kavram-ve-alan, yalniz-alan. known_edge_cases: anlam-yok, esit-yon. boundaries: cagri (boş metin).

## Kullanım

Geçerli çağrı (vektör `dosyayi-sil`):

```sh
printf '%s' '{"dil": "tr", "metin": "dosyayı sil"}' | python3 -B tool/main.py; echo "çıkış $?"
```

Çıktı: `{"ok":true,"result":{"anlam":[{"alanlar":["music"],"kavram":"dosya","ozellik":["dosya"],"sozcuk":"dosyayı"},{"alanlar":["alarm","calendar","email","lists","play"],"kavram":"silmek","ozellik":["silme"],"sozcuk":"sil"}],"durum":"kesin","yon":{"alanlar":["alarm","calendar","email","lists","music","play"],"sozcuk_sayisi":1}}}`, çıkış 0.

Geçersiz çağrı (vektör `dil-fr`): `{"dil": "fr", "metin": "bonjour"}` -> `INVALID_INPUT`, çıkış 2.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı, tr/en dışı dil), `INTERNAL_ERROR`.
