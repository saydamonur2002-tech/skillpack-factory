# LLM standardı, kategori 5–8: mantık, arama, doğrulama, planlama (2026-12-19)

Kullanıcı "sana bırakıyorum, hepsini bitir" dedi; küçük sözleşme belirsizlikleri en makul okumayla çözüldü, kural eklenmedi. Hat: sözleşme → KUDÜS ve BABİL ayrı → kilit → hakem (gerçek CLI + pytest) → `--denetle` → kapı.

| Kategori | Beceri | Vektör | Hakem |
|---|---|---|---|
| 5 mantık | truth-table | 84 | PASS ilk koşu |
| 5 | cnf-sat-check | 45 | PASS ilk koşu |
| 5 | finite-csp-solve | 67 | PASS ilk koşu |
| 5 | rule-forward-chain | 41 | PASS ilk koşu |
| 6 arama | text-search-bm25 | 40 | PASS ilk koşu |
| 6 | fuzzy-match-levenshtein | 32 | PASS ilk koşu |
| 6 | keyword-in-context | 55 | PASS ilk koşu |
| 7 doğrulama | email-syntax-check | 70 | PASS ilk koşu |
| 7 | date-validate | 75 | PASS ilk koşu |
| 8 planlama | calendar-free-slots | 63 | PASS ilk koşu |
| 8 | weighted-priority-sort | 66 | PASS ilk koşu |

Hepsi özgün, doğruluk bağımsız, yalnız standart kütüphane; yeniden üretim ayni. Kapı GECTI; orta açık bulgu 150’den 224’e çıktı, artış email-syntax-check vektörlerindeki RFC 2606 ayrılmış alan adlı test adresleri (D-SIR eposta deseni). İstisna eklenmedi.

## Ajanların işaret ettiği, sözleşmenin harfiyle çözülen yerler

- Tam sayı alanında JSON `3.0`: uygulama reddeder; CLI'da JCS onu `3` yapar, bu yüzden yalnız doğrudan çağrıda fark eder.
- "Karakter" sınırları Unicode kod noktası olarak sayıldı (sınır vektörleri ASCII).
- truth-table: `result` adlı değişken sütun adı çakışması yaratır (vektörde yok); ifade başında/sonunda boşluk geçerli sayıldı.
- finite-csp-solve: zor ve çözümsüz bazı girdilerde arama 3 sn CPU sınırını aşabilir (en kötü durum üstel). Aynı adla ikili kısıt geçerli sayıldı.
- text-search-bm25: eşitlik ham float puanla; `id` harf duyarlı.
- keyword-in-context: geçiş yoksa `hits` boş liste.
- calendar-free-slots: `busy` boş dizi geçerli; gün dışındaki dolu aralık da `start < end` kuralına uymalı.
