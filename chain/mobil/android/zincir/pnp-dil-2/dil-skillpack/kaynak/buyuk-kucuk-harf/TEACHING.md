# Öğretim kaydı: skillpack-dil-buyuk-kucuk-harf

Sürüm: 0.1.0

## Kullanıcının sözleri (19 Ara)

- "Llm chat-botun yapabileceği 36 dil skillpack lazım. Her biri ayrı fonksiyona sahip olmalı. dilin bir işlevini yapabilmeli."
- Onaylanan liste, 4: "Büyük ve küçük harf: harfi o dilin kuralıyla çevirir (Türkçedeki i ve İ gibi)." Onay: "Onaylıyorum".

## Benim seçimlerim

- Dil listesi hafızadan (assets/dil-hafizasi.json, `_diller`, 50 dil).
- tr ve az için i/İ, ı/I kuralı; öteki diller Python'un Unicode kuralı.
- Başlık biçiminde sözcük = boşlukla ayrılan parça; ilk harf büyük, kalanı küçük.
- Büyük-küçük ayrımı olmayan metinde `bilmiyorum`.
- Biçim: skillpack-sirala 0.1.0 (zincir doğrulayıcı 6.2.2-b ailesi), Skillpack 3.0.0 function profili.

## 0.2.0 (19 Ara 2026)

- Onur: "ve son bir set=>basit küme mimarisi=>yani dili ayrı kümelere koy." ve "bölelim".
- Hafıza artık dil başına ayrı küme: assets/diller/<dil>.json. Her kümenin asalları 2'den başlar; Leibniz sayıları o dilin kümesinden hesaplanır. Kümeler arası köprü yalnız etiket adıdır.
- Yalnız hafızayı okuyan satırlar değişti; kural kodu aynı.
