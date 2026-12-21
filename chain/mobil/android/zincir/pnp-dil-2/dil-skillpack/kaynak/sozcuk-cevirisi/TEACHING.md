# Öğretim kaydı: skillpack-dil-sozcuk-cevirisi

Sürüm: 0.1.0

## Kullanıcının sözleri (19 Ara)

- "Llm chat-botun yapabileceği 36 dil skillpack lazım. Her biri ayrı fonksiyona sahip olmalı. dilin bir işlevini yapabilmeli."
- "50 farklı dil ekle=>liebnez mimarisi ile.çalısan bir yapı."
- Onaylanan liste, 14: "Sözcük çevirisi: bir sözcüğün 50 dildeki karşılığını sözlükten verir." Onay: "Onaylıyorum".

## Benim seçimlerim

- hedef_diller yoksa 50 dilin hepsi, kaynak dil dahil; yinelenen hedef dil girdi hatası.
- Karşılığı olmayan diller `eksik_diller`de; sözcük kaynak dilde yoksa `bilmiyorum`.
- Biçim: skillpack-sirala 0.1.0 (zincir doğrulayıcı 6.2.2-b ailesi), Skillpack 3.0.0 function profili.

## 0.2.0 (19 Ara 2026)

- Onur: "ve son bir set=>basit küme mimarisi=>yani dili ayrı kümelere koy." ve "bölelim".
- Hafıza artık dil başına ayrı küme: assets/diller/<dil>.json. Her kümenin asalları 2'den başlar; Leibniz sayıları o dilin kümesinden hesaplanır. Kümeler arası köprü yalnız etiket adıdır.
- Yalnız hafızayı okuyan satırlar değişti; kural kodu aynı.
