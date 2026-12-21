# Öğretim kaydı: skillpack-dil-ozel-ad-bulma

Sürüm: 0.1.0

## Kullanıcının sözleri (19 Ara)

- "Llm chat-botun yapabileceği 36 dil skillpack lazım. Her biri ayrı fonksiyona sahip olmalı. dilin bir işlevini yapabilmeli."
- "50 farklı dil ekle=>liebnez mimarisi ile.çalısan bir yapı."
- Onaylanan liste, 31: "Özel ad bulma: kişi, yer ve kurum adlarını sözlüğe bakarak seçer." Onay: "Onaylıyorum".

## Benim seçimlerim

- Tür yalnız hafızadaki özellikten (ozel_kisi/ozel_yer/ozel_kurum); hafızada olmayan büyük harfli sözcükler türsüz ayrı liste.
- tr'de kesme sonrası ek, en'de 's atılır; tümce başı ve kısaltma kuralı SKILL.md'de.
- Hiç ad yoksa kesin + boş liste; metinde hiç sözcük yoksa `bilmiyorum`.
- Biçim: skillpack-sirala 0.1.0 (zincir doğrulayıcı 6.2.2-b ailesi), Skillpack 3.0.0 function profili.

## 0.2.0 (19 Ara 2026)

- Onur: "ve son bir set=>basit küme mimarisi=>yani dili ayrı kümelere koy." ve "bölelim".
- Hafıza artık dil başına ayrı küme: assets/diller/<dil>.json. Her kümenin asalları 2'den başlar; Leibniz sayıları o dilin kümesinden hesaplanır. Kümeler arası köprü yalnız etiket adıdır.
- Yalnız hafızayı okuyan satırlar değişti; kural kodu aynı.
