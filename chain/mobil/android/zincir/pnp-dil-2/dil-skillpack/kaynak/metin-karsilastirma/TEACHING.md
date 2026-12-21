# Öğretim kaydı: skillpack-dil-metin-karsilastirma

Sürüm: 0.1.0

## Kullanıcının sözleri (19 Ara)

- "Llm chat-botun yapabileceği 36 dil skillpack lazım. Her biri ayrı fonksiyona sahip olmalı. dilin bir işlevini yapabilmeli."
- Onaylanan liste, 35: "Metin karşılaştırma: iki metnin farkını sözcük düzeyinde gösterir." Onay: "Onaylıyorum".

## Benim seçimlerim

- LCS dinamik programlama; eşitlikte silinen önce.
- Sınır 400 sözcük / 3.000 karakter (yanıt 65.536 bayta sığsın diye; örnekteki 2.000 sözcük bu sınıra sığmıyor).
- Boş metinde tahmin yok: `bilmiyorum`. Paket hafıza dosyası okumaz.
- Biçim: skillpack-sirala 0.1.0 (zincir doğrulayıcı 6.2.2-b ailesi), Skillpack 3.0.0 function profili.
