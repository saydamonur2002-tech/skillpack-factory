# Öğretim kaydı: skillpack-dil-es-anlamli

Sürüm: 0.1.0

## Kullanıcının sözleri (19 Ara)

- "Llm chat-botun yapabileceği 36 dil skillpack lazım. Her biri ayrı fonksiyona sahip olmalı. dilin bir işlevini yapabilmeli."
- "50 farklı dil ekle=>liebnez mimarisi ile.çalısan bir yapı."
- Onaylanan liste, 12: "Eş anlamlı: Leibniz sözlüğünde aynı etiketi taşıyan sözcükleri verir." Onay: "Onaylıyorum".

## Benim seçimlerim

- Anlam = etiket; aynı dil, aynı etiket = eş anlamlı. Sözcüğün kendisi listeye girmez; sıra kod noktası sırası.
- Girdi: baş/son boşluk atılır, NFC, o dilin küçük harf kuralı (tr/az: I -> ı, İ -> i).
- Hafızada olmayan sözcükte tahmin yok: `bilmiyorum`. Varsa ve eşi yoksa `kesin` ve boş liste.
- Biçim: skillpack-sirala 0.1.0 (zincir doğrulayıcı 6.2.2-b ailesi), Skillpack 3.0.0 function profili.

## 0.2.0 (19 Ara 2026)

- Onur: "ve son bir set=>basit küme mimarisi=>yani dili ayrı kümelere koy." ve "bölelim".
- Hafıza artık dil başına ayrı küme: assets/diller/<dil>.json. Her kümenin asalları 2'den başlar; Leibniz sayıları o dilin kümesinden hesaplanır. Kümeler arası köprü yalnız etiket adıdır.
- Yalnız hafızayı okuyan satırlar değişti; kural kodu aynı.
