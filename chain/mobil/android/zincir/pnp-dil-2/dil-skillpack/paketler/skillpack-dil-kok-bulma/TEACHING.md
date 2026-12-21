# Öğretim kaydı: skillpack-dil-kok-bulma

Sürüm: 0.1.0

## Kullanıcının sözleri (19 Ara)

- "Llm chat-botun yapabileceği 36 dil skillpack lazım. Her biri ayrı fonksiyona sahip olmalı. dilin bir işlevini yapabilmeli."
- "50 farklı dil ekle=>liebnez mimarisi ile.çalısan bir yapı."
- Onaylanan liste, 7: "Kök bulma: ekleri ayırıp kökü verir." Onay: "Onaylıyorum".

## Benim seçimlerim

- tr ve en. tr: ekler sondan ayrılır; ayırma ortak Türkçe ek tablosuyla yeniden çekilip sözcüğe eşitse geçerli. Kök hafızada olmalı (fiil mastarsız gövde); en uzun kök.
- Aynı kökün birden çok ayırması varsa en çok ek ayrılan, eşitlikte tablo sırası. Kesme işaretinde kök kesmeden öncesi.
- en: -s, -es, -ies, -ed, -ing; e geri konur, ikiz ünsüz teklenir; sonra hafızadaki düzensiz biçim.
- Kök hafızada yoksa tahmin yok: `bilmiyorum`.
- Biçim: skillpack-sirala 0.1.0 (zincir doğrulayıcı 6.2.2-b ailesi), Skillpack 3.0.0 function profili.

## 0.2.0 (19 Ara 2026)

- Onur: "ve son bir set=>basit küme mimarisi=>yani dili ayrı kümelere koy." ve "bölelim".
- Hafıza artık dil başına ayrı küme: assets/diller/<dil>.json. Her kümenin asalları 2'den başlar; Leibniz sayıları o dilin kümesinden hesaplanır. Kümeler arası köprü yalnız etiket adıdır.
- Yalnız hafızayı okuyan satırlar değişti; kural kodu aynı.
