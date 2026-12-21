---
name: skillpack-dil-nesne
description: "heidegger=>sual hangi nesneyi istiyorsa o verilier.(karsıt olarak aktarılan konut geri yansıtılır) dil varlığı yansıtır"
---

# skillpack-dil-nesne

## Görev

Heidegger yuvası. Usta'nın kuralı (19 Ara 2026, kendi sözleri, aynen):

> heidegger=>sual hangi nesneyi istiyorsa o verilier.(karsıt olarak aktarılan konut geri yansıtılır) dil varlığı yansıtır

Temel kural: "anlam+işlev=>içerik temel kural"

Küme: "ve son bir set=>basit küme mimarisi=>yani dili ayrı kümelere koy.=>"

Katmanlar: "yapı=>wittgenstein=yapı/weisgerber=>anlam/heidegger=>özne-nesne ilşkisi yapabilir misin"

Yuva karar vermez; kendi parçasını tek vektöre koyar. Kararı dil arayüzü verir.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)
- `dil`: `tr` ya da `en`. `tumce`: metin.

## Kodun yaptığı

1. `assets/iliski.json`'daki bir ifade sualde sözcük sınırıyla geçerse o nesne türü verilir (en uzun ifade önce).
2. tr: son sözcükten önceki sözcüklerde, kökü dil kümesinde ad olan ve belirtme eki taşıyan ilk sözcük sualin istediği nesnedir (kavram adıyla).
3. tr: son sözcük olumsuz buyruksa (gövde + -mA, -mAyIn, -mAyInIz; gövde hafızada fiil) komut karşıt aktarılmıştır; gövde `karsit.yansima` olarak geri yansıtılır.
4. Özne ve yüklem verilmez. Hiçbiri yoksa `bilmiyorum`.

## Kapsam kimlikleri

- input_partitions: belirtme-eki, iliski-ifadesi, karsit-komut. known_edge_cases: nesne-yok. boundaries: cagri (boş metin).

## Kullanım

Geçerli çağrı (vektör `dosyayi-sil`):

```sh
printf '%s' '{"dil": "tr", "tumce": "dosyayı sil"}' | python3 -B tool/main.py; echo "çıkış $?"
```

Çıktı: `{"ok":true,"result":{"durum":"kesin","nesne":{"kavram":"dosya","kaynak":"belirtme-eki","sozcuk":"dosyayı"}}}`, çıkış 0.

Geçersiz çağrı (vektör `dil-fr`): `{"dil": "fr", "tumce": "x"}` -> `INVALID_INPUT`, çıkış 2.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı, tr/en dışı dil), `INTERNAL_ERROR`.
