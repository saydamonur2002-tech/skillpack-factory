# Öğretim kaydı: skillpack-dil-tumce-cevirisi

Sürüm: 0.1.0

## Kullanıcının sözleri (19 Ara)

- "Llm chat-botun yapabileceği 36 dil skillpack lazım. Her biri ayrı fonksiyona sahip olmalı. dilin bir işlevini yapabilmeli."
- Onaylanan liste, 36: "Tümce çevirisi: kalıp bir tümceyi sözlükle ve dilbilgisi kuralıyla başka bir dile çevirir." Onay: "Onaylıyorum".

## Benim seçimlerim

- Yalnız tr <-> en, üç kalıp. Kavram eşlemesi assets/dil-hafizasi.json dosyasından.
- Hedefte birden çok sözcük varsa hedef dilin abece sırasıyla ilki; tr hedefte -DIr eksiz biçim.
- Kalıp dışı tümce ya da hafızada olmayan sözcükte tahmin yok: `bilmiyorum`.
- Biçim: skillpack-sirala 0.1.0 (zincir doğrulayıcı 6.2.2-b ailesi), Skillpack 3.0.0 function profili.

## 0.2.0 (19 Ara 2026)

- Onur: "ve son bir set=>basit küme mimarisi=>yani dili ayrı kümelere koy." ve "bölelim".
- Hafıza artık dil başına ayrı küme: assets/diller/<dil>.json. Her kümenin asalları 2'den başlar; Leibniz sayıları o dilin kümesinden hesaplanır. Kümeler arası köprü yalnız etiket adıdır.
- Yalnız hafızayı okuyan satırlar değişti; kural kodu aynı.
