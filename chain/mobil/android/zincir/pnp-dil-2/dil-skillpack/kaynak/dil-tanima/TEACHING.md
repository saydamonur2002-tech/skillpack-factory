# Öğretim kaydı: skillpack-dil-dil-tanima

Sürüm: 0.1.0

## Kullanıcının sözleri (19 Ara)

- "Llm chat-botun yapabileceği 36 dil skillpack lazım. Her biri ayrı fonksiyona sahip olmalı. dilin bir işlevini yapabilmeli."
- "50 farklı dil ekle=>liebnez mimarisi ile.çalısan bir yapı."
- Onaylanan liste, 16: "Dil tanıma: metnin hangi dilde olduğunu harflerinden ve sözcüklerinden bulur." Onay: "Onaylıyorum".

## Benim seçimlerim

- Yazı sistemi aday dilleri daraltır; aday tekse kesin.
- Sıralama önce sözcük eşleşmesi, sonra ayırt edici harf sayısı; eşitlik ya da hiç kanıt yoksa `bilmiyorum` ve adaylar.
- Ayırt edici harf tablosu (SKILL.md) benim; zh/ja/th'de boşluksuz en uzun eşleşme.
- Biçim: skillpack-sirala 0.1.0 (zincir doğrulayıcı 6.2.2-b ailesi), Skillpack 3.0.0 function profili.

## 0.2.0 (19 Ara 2026)

- Onur: "ve son bir set=>basit küme mimarisi=>yani dili ayrı kümelere koy." ve "bölelim".
- Hafıza artık dil başına ayrı küme: assets/diller/<dil>.json. Her kümenin asalları 2'den başlar; Leibniz sayıları o dilin kümesinden hesaplanır. Kümeler arası köprü yalnız etiket adıdır.
- Yalnız hafızayı okuyan satırlar değişti; kural kodu aynı.
