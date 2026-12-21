# Öğretim kaydı: skillpack-dil-tumce-turu

Sürüm: 0.1.0

## Kullanıcının sözleri (19 Ara)

- "Llm chat-botun yapabileceği 36 dil skillpack lazım. Her biri ayrı fonksiyona sahip olmalı. dilin bir işlevini yapabilmeli."
- "50 farklı dil ekle=>liebnez mimarisi ile.çalısan bir yapı."
- Onaylanan liste, 20: "Tümce türü: tümcenin soru, emir, bildirme ya da ünlem olduğunu söyler." Onay: "Onaylıyorum".

## Benim seçimlerim

- Sıra: ? -> emir -> ! -> soru eki / soru sözcüğü -> bildirme. Emir ! işaretinden önce gelir; ! soru sözcüğünden önce gelir.
- tr emir gövde+(y)In / (y)InIz ortak Türkçe ek tablosuyla kurulur. en soru sözcüğü yalnız ilk sözcükte.
- Sözcük yoksa tahmin yok: `bilmiyorum`.
- Biçim: skillpack-sirala 0.1.0 (zincir doğrulayıcı 6.2.2-b ailesi), Skillpack 3.0.0 function profili.

## 0.2.0 (19 Ara 2026)

- Onur: "ve son bir set=>basit küme mimarisi=>yani dili ayrı kümelere koy." ve "bölelim".
- Hafıza artık dil başına ayrı küme: assets/diller/<dil>.json. Her kümenin asalları 2'den başlar; Leibniz sayıları o dilin kümesinden hesaplanır. Kümeler arası köprü yalnız etiket adıdır.
- Yalnız hafızayı okuyan satırlar değişti; kural kodu aynı.
