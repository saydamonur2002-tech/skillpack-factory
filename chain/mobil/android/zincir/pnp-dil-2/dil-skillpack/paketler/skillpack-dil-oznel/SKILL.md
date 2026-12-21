---
name: skillpack-dil-oznel
description: "ponty=>subjektif durum bildiren kavramlar nedensellik dısı tutulur.fenomon dünya görüşü olumsuz kavrama giderse saglık önerisi sunulur.(kural) .olumlu kavrama giderse (karsıt öneri sunulur(şüphe)"
---

# skillpack-dil-oznel

## Görev

Merleau-Ponty yuvası. Usta'nın kuralı (19 Ara 2026, kendi sözleri, aynen):

> ponty=>subjektif durum bildiren kavramlar nedensellik dısı tutulur.fenomon dünya görüşü olumsuz kavrama giderse saglık önerisi sunulur.(kural) .olumlu kavrama giderse (karsıt öneri sunulur(şüphe)

Temel kural: "anlam+işlev=>içerik temel kural"

Küme: "ve son bir set=>basit küme mimarisi=>yani dili ayrı kümelere koy.=>"

Katmanlar: "yapı=>wittgenstein=yapı/weisgerber=>anlam/heidegger=>özne-nesne ilşkisi yapabilir misin"

Yuva karar vermez; kendi parçasını tek vektöre koyar. Kararı dil arayüzü verir.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)
- `dil`: `tr` ya da `en`. `metin`: metin.

## Kodun yaptığı

1. Metin küçültülür, noktalama atılır. `assets/oznel.json`'daki öznel ifadeler (leibniz-hafiza oznel.txt'nin satır satır JSON hâli) sözcük sınırıyla aranır, en uzun ifade önce.
2. Bulunan ifade nedensellik dışı tutulur: `nedensellik_disi: true`; iş zincirine girmez.
3. Olumsuzsa veri dosyasındaki sağlık önerisi (`oneri_turu: saglik-onerisi`), olumluysa şüphe önerisi (`oneri_turu: suphe`) verilir. Öneri tümceleri veridedir, kodda değil.
4. Veride olmayan ifade `bilmiyorum`. Kriz bildiren ifadeler veride yoktur; paket onları tanımaz.

## Kapsam kimlikleri

- input_partitions: olumlu-oznel, olumsuz-oznel. known_edge_cases: oznel-ifade-yok. boundaries: cagri (boş metin).

## Kullanım

Geçerli çağrı (vektör `yorgunum`):

```sh
printf '%s' '{"dil": "tr", "metin": "Bugün çok yorgunum."}' | python3 -B tool/main.py; echo "çıkış $?"
```

Çıktı: `{"ok":true,"result":{"durum":"kesin","ifade":"yorgunum","nedensellik_disi":true,"oneri":"Dinlenmeye zaman ayırmak ve güvendiğin biriyle konuşmak iyi gelebilir. Bu durum sürerse bir sağlık uzmanına danışmak yararlı olur.","oneri_turu":"saglik-onerisi","yon":"olumsuz"}}`, çıkış 0.

Geçersiz çağrı (vektör `dil-fr`): `{"dil": "fr", "metin": "x"}` -> `INVALID_INPUT`, çıkış 2.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı, tr/en dışı dil), `INTERNAL_ERROR`.
