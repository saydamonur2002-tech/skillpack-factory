# Öğretim kaydı: skillpack-dil-ozet

Sürüm: 0.1.0

## Kullanıcının sözleri (19 Ara)

- "Llm chat-botun yapabileceği 36 dil skillpack lazım. Her biri ayrı fonksiyona sahip olmalı. dilin bir işlevini yapabilmeli."
- "50 farklı dil ekle=>liebnez mimarisi ile.çalısan bir yapı."
- Onaylanan liste, 33: "Özet: metinden en çok anahtar sözcük taşıyan tümceleri seçer, yeni tümce yazmaz." Onay: "Onaylıyorum".

## Benim seçimlerim

- Tümce puanı her sözcük geçişinin metin sıklığı toplamı (yineleme sayılır); eşitlikte erken tümce.
- Tümce sınırı ve kısaltma kuralı SKILL.md'de; tümceler yalnız baş/son boşluğu atılarak verilir.
- Seçilen tümcelerdeki hafıza sözcüklerinin etiketi ve Leibniz sayısı eklenir.
- Biçim: skillpack-sirala 0.1.0 (zincir doğrulayıcı 6.2.2-b ailesi), Skillpack 3.0.0 function profili.

## 0.2.0 (19 Ara 2026)

- Onur: "ve son bir set=>basit küme mimarisi=>yani dili ayrı kümelere koy." ve "bölelim".
- Hafıza artık dil başına ayrı küme: assets/diller/<dil>.json. Her kümenin asalları 2'den başlar; Leibniz sayıları o dilin kümesinden hesaplanır. Kümeler arası köprü yalnız etiket adıdır.
- Yalnız hafızayı okuyan satırlar değişti; kural kodu aynı.
