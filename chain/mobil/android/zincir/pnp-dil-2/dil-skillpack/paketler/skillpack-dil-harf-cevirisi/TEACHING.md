# Öğretim kaydı: skillpack-dil-harf-cevirisi

Sürüm: 0.1.0

## Kullanıcının sözleri (19 Ara)

- "Llm chat-botun yapabileceği 36 dil skillpack lazım. Her biri ayrı fonksiyona sahip olmalı. dilin bir işlevini yapabilmeli."
- Onaylanan liste, 3: "Harf çevirisi: Kiril, Yunan ve Arap harflerini Latin harflerine çevirir." Onay: "Onaylıyorum".

## Benim seçimlerim

- Kiril için ISO 9:1995, Yunan için ELOT 743'ün basit harf-harf biçimi, Arap için DIN 31635 ünsüz değerleri.
- Arapçada çıktı ünsüz iskeletidir; harekeler atılır.
- Tabloda olmayan harf aynen kalır ve `cevrilmeyen` listesinde verilir; seçilen yazının hiç harfi yoksa `bilmiyorum`.
- Biçim: skillpack-sirala 0.1.0 (zincir doğrulayıcı 6.2.2-b ailesi), Skillpack 3.0.0 function profili.
