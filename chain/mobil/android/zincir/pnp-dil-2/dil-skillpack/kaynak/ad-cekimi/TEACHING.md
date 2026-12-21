# Öğretim kaydı: skillpack-dil-ad-cekimi

Sürüm: 0.1.0

## Kullanıcının sözleri (19 Ara)

- "Llm chat-botun yapabileceği 36 dil skillpack lazım. Her biri ayrı fonksiyona sahip olmalı. dilin bir işlevini yapabilmeli."
- Onaylanan liste, 9: "Ad çekimi: kökle ekleri birleştirir (ev, çoğul, bulunma: evlerde)." Onay: "Onaylıyorum".

## Benim seçimlerim

- tr: ortak Türkçe ek tablosu (ünlü uyumu, dört yönlü i, d/t, kaynaştırma, yumuşama). Yumuşama genellemesi: çok heceli yumuşar, tek heceli yumuşamaz; istisnalar SKILL.md'de yazılı, kodda yok.
- 3. kişi iyelikten sonra hâlde n; çoğul + iyelik_3c -> -lArI; su/ne y alır.
- en: yalnız çoğul (+s, +es, -ies); başka ek INVALID_INPUT.
- Ek sırası bozuksa INVALID_INPUT. Ünlüsüz ya da harf dışı kökte tahmin yok: `bilmiyorum`.
- Paket hafıza okumaz.
- Biçim: skillpack-sirala 0.1.0 (zincir doğrulayıcı 6.2.2-b ailesi), Skillpack 3.0.0 function profili.
