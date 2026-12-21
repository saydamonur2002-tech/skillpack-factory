# Öğretim kaydı: skillpack-dil-zaman-bulma

Sürüm: 0.1.0

## Kullanıcının sözleri (19 Ara)

- "Llm chat-botun yapabileceği 36 dil skillpack lazım. Her biri ayrı fonksiyona sahip olmalı. dilin bir işlevini yapabilmeli."
- "50 farklı dil ekle=>liebnez mimarisi ile.çalısan bir yapı."
- Onaylanan liste, 22: "Zaman bulma: yüklemin zamanını söyler (geçmiş, şimdiki, gelecek)." Onay: "Onaylıyorum".

## Benim seçimlerim

- tr yüklem ortak Türkçe ek tablosuyla çözülür; sıra: hafızada ad -> hafızadaki fiil gövdesi -> -DIr -> en kısa gövde -> hafızadaki ad kökünün çekimi -> bilmiyorum.
- en: won't ve 'll will sayılır; was, were, did, had geçmiş işareti; read gibi yalınla aynı geçmiş biçim sayılmaz.
- Çözülemezse ya da zamanlar çelişirse tahmin yok: `bilmiyorum`.
- Biçim: skillpack-sirala 0.1.0 (zincir doğrulayıcı 6.2.2-b ailesi), Skillpack 3.0.0 function profili.

## 0.2.0 (19 Ara 2026)

- Onur: "ve son bir set=>basit küme mimarisi=>yani dili ayrı kümelere koy." ve "bölelim".
- Hafıza artık dil başına ayrı küme: assets/diller/<dil>.json. Her kümenin asalları 2'den başlar; Leibniz sayıları o dilin kümesinden hesaplanır. Kümeler arası köprü yalnız etiket adıdır.
- Yalnız hafızayı okuyan satırlar değişti; kural kodu aynı.
