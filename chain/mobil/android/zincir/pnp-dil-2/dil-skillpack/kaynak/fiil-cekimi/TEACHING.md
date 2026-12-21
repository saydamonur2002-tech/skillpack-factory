# Öğretim kaydı: skillpack-dil-fiil-cekimi

Sürüm: 0.1.0

## Kullanıcının sözleri (19 Ara)

- "Llm chat-botun yapabileceği 36 dil skillpack lazım. Her biri ayrı fonksiyona sahip olmalı. dilin bir işlevini yapabilmeli."
- "50 farklı dil ekle=>liebnez mimarisi ile.çalısan bir yapı."
- Onaylanan liste, 10: "Fiil çekimi: fiili kişiye ve zamana göre çeker." Onay: "Onaylıyorum".

## Benim seçimlerim

- tr: ortak Türkçe ek tablosu; gövde mastarsız; geniş zaman -Ar/-Ir/-r ve 13 gövdelik -Ir listesi; olumsuz -mA, -mAz, -mAm, -mAyIz.
- tr fiil -mak/-mek ile bitmiyorsa INVALID_INPUT; bitiyorsa hafızaya bakılmadan kural uygulanır.
- en: zamirle verilir (3t "he"); biçimler hafızadan, yalın biçimi tutmazsa düzenli kural; fiil hafızada yoksa `bilmiyorum`.
- Biçim: skillpack-sirala 0.1.0 (zincir doğrulayıcı 6.2.2-b ailesi), Skillpack 3.0.0 function profili.

## 0.2.0 (19 Ara 2026)

- Onur: "ve son bir set=>basit küme mimarisi=>yani dili ayrı kümelere koy." ve "bölelim".
- Hafıza artık dil başına ayrı küme: assets/diller/<dil>.json. Her kümenin asalları 2'den başlar; Leibniz sayıları o dilin kümesinden hesaplanır. Kümeler arası köprü yalnız etiket adıdır.
- Yalnız hafızayı okuyan satırlar değişti; kural kodu aynı.
