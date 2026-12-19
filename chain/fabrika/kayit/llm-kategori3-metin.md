# LLM standardı, kategori 3: temel metin işleme (2026-12-19)

Hat: sözleşme (yürütücü) → KUDÜS (2 ajan, /home/claude/kudus) ve BABİL (2 ajan) birbirini görmeden → `hat.py kilitle` → `hat.py hakem` (uret.py ile ZIP, açılan arşivden gerçek CLI, pytest) → `uret.py --denetle` → `kalite/kapi.py`.

| Beceri | Vektör | Hakem (gerçek CLI + pytest) | Yeniden üretim |
|---|---|---|---|
| text-stats | 31 | PASS ilk koşu | ayni |
| text-normalize | 50 | PASS ilk koşu | ayni |
| text-diff-lines | 27 | PASS ilk koşu | ayni |
| text-dedupe-lines | 45 | PASS ilk koşu | ayni |
| text-slugify | 50 | PASS ilk koşu | ayni |
| template-fill | 48 | PASS ilk koşu | ayni |

Hepsi özgün uygulama, doğruluk düzeyi bağımsız, yalnız Python standart kütüphanesi. Kapı GECTI; açık bulgu sayısı değişmedi (orta 62, düşük 11; kullanıcı kararıyla istisna eklenmedi).

## Ajanların belirsiz bulduğu yerler (sözleşmenin harfiyle uygulandı, usta kararı bekliyor)

- text-slugify: ayrışmayan ASCII dışı karakter ayırıcı bırakmadan silinir (`a—b` → `ab`, `a日b` → `ab`), NFKD'si boşluk olan U+00A0, U+3000 ise ayırıcı olur. U+007F "U+007F üstü" sözüne göre ASCII sayıldı, ayırıcı olur. Tablo NFKD'den önce bir kez uygulanır.
- text-normalize: `ensure` için "sonuç boş değilse" kırpmadan sonraki metin diye okundu (`"  \t"` → `""`). `tabs_to_spaces` için JSON `4.0` geçersiz sayılır (yalnız tam sayı). Satır bölmeyen dikey boşluklarda (U+000B, U+0085, U+2028) sekme sütunu sıfırlanmaz; vektöre konmadı.
- text-stats, text-diff-lines, text-dedupe-lines: satır sonu yalnız LF, CRLF, CR. U+000B, U+000C, U+001C–U+001F, U+0085, U+2028, U+2029 boşluk sayılır ama satır bölmez (Python `splitlines` farklı davranır).
- text-dedupe-lines: `"x\n\rx"` → `"x\n"` (LF+CR iki satır sonu, ortada boş satır var).
- text-diff-lines: 2000 × 2000 ortak satırsız vektör süre sınırına takılmadan geçti.
- template-fill: `values` anahtarı `"a\n"` geçersiz (tam eşleşme). Yer tutucu oluşturmayan `{{x-y}}` eksik sayılmaz. `error` kipinde `missing` hep boş liste.
- Eşi olmayan vekil karakterler JSON katmanında (INVALID_JSON) kalır; vektöre konmadı.
