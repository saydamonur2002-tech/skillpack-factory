# Öğretim kaydı: skillpack-dil-tumce-donusturme

Sürüm: 0.1.0

## Kullanıcının sözleri (19 Ara)

- "Llm chat-botun yapabileceği 36 dil skillpack lazım. Her biri ayrı fonksiyona sahip olmalı. dilin bir işlevini yapabilmeli."
- Onaylanan liste, 23: "Tümce dönüştürme: etken tümceyi edilgene, olumluyu olumsuza çevirir." Onay: "Onaylıyorum".

## Benim seçimlerim

- tr ve en; olumsuzun tersi olarak olumlu da var. Kural kodda, sözcük bilgisi assets/dil-hafizasi.json dosyasında.
- Zaten olumsuz/olumlu tümce, kalıp dışı tümce ve iki türlü okunabilen yüklem için tahmin yok: `bilmiyorum`.
- Biçim: skillpack-sirala 0.1.0 (zincir doğrulayıcı 6.2.2-b ailesi), Skillpack 3.0.0 function profili.

## 0.2.0 (19 Ara 2026)

- Onur: "ve son bir set=>basit küme mimarisi=>yani dili ayrı kümelere koy." ve "bölelim".
- Hafıza artık dil başına ayrı küme: assets/diller/<dil>.json. Her kümenin asalları 2'den başlar; Leibniz sayıları o dilin kümesinden hesaplanır. Kümeler arası köprü yalnız etiket adıdır.
- Yalnız hafızayı okuyan satırlar değişti; kural kodu aynı.
