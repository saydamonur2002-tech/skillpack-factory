---
name: skillpack-dil-ozet
description: "Türkçe ya da İngilizce metinden çıkarımsal özet: tümcelere böler, durak sözcükleri atılmış sözcük sıklıklarıyla tümceleri puanlar, en yüksek puanlı tümceleri metindeki sırasıyla ve değiştirmeden verir; yeni tümce yazmaz. Paket çağırmaz; metin özeti gerektiğinde seçilir."
---

# skillpack-dil-ozet

## Görev

Metinden en çok anahtar sözcük taşıyan tümceleri seçer. Tek işi budur.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

- `dil`: `tr` ya da `en`. `metin`: 1-20.000 karakter. `tumce_sayisi`: 1-20.
- `kesin`: `tumceler` [{sira (1'den), tumce, puan}] metin sırasıyla; `toplam_tumce`; `kavramlar` [{sozcuk, etiket, leibniz}] (seçilen tümcelerde hafızada bulunan sözcükler, ilk geçiş sırası).
- `bilmiyorum`: `neden` = `tumce-yok` | `icerikli-sozcuk-yok`.

## Kural

1. Tümce sınırı: . ! ? (ardışık olanlar tek sınır, ör. "?!", "...") ardından boşluk ya da metin sonu. Tek "." hafızadaki `kisaltmalar[dil]` listesinden bir kısaltmanın noktasıysa (ör. Dr., örn.) sınır değildir. Son sınırdan sonra kalan metin de tümcedir. Tümcenin baş/son boşluğu atılır, içi değiştirilmez.
2. Sözcükler: harf dizileri (kesme sözcükte kalır; tr'de kesme sonrası ek, en'de 's atılır), o dilin küçük harf kuralıyla küçültülür (tr: I -> ı, İ -> i), `durak_sozcukler[dil]` atılır. Sıklık tüm metin üzerinden.
3. Tümce puanı = tümcedeki her sözcük geçişinin metin sıklıkları toplamı.
4. En yüksek `tumce_sayisi` tümce (eşitse erken olan), metin sırasıyla. Tümce sayısı azsa hepsi.

## Sınırlar

Kök bulmaz (kedi / kediyi ayrı sözcük); satır sonu tek başına tümce bitirmez; uzun tümceler daha çok puan alır (normalleştirme yok). Kısaltma listesi hafızadakilerle sınırlı.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı, tumce_sayisi 1-20 dışı), `INTERNAL_ERROR`.
