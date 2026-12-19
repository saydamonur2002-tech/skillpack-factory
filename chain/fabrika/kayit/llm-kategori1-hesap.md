# LLM standardı, kategori 1: Hesap ve matematik

- Tarih: 2026-12-19
- Dal: llm-standart (main'e birleştirilmedi; usta onayı bekliyor)
- Katalog: chain/katalog-llm/KATALOG-LLM.md (17 kategori, 50 yeni beceri)
- Roller: Tasarım (sözleşme, yürütücü oturum), KUDÜS (iki ajan, perform görmeden), BABİL (iki ajan, tanım görmeden), hakem (hat.py), kapı.

## Hakem

| Beceri | Vektör | Hüküm |
|---|---|---|
| expression-evaluate | 69 | İlk koşu FAIL 1/69, düzeltmeden sonra PASS 69/69 |
| percent-change | 51 | PASS ilk koşu |
| fraction-reduce | 41 | PASS ilk koşu |
| gcd-lcm | 38 | PASS ilk koşu |
| prime-factorize | 38 | PASS ilk koşu |
| number-base-convert | 41 | PASS ilk koşu |
| linear-system-solve | 44 | PASS ilk koşu |
| quadratic-solve | 37 | PASS ilk koşu |

Sınır: bu konteynerde rfc8785 kurulu değil. Hakem iş kuralını (perform) doğrudan çağırdı; gerçek CLI koşusu (`cli: null`), pytest ve `uret.py` paket kurulumu yapılmadı. ZIP arşivleri üretilmedi. Ortam kurulunca (requirements-runtime.txt, hash'li) hakem yeniden koşulacak.

## FAIL ve düzeltme

- expression-evaluate `magnitude-limit` vektörü: `10^50*10^50/10^99` satırında kod "geçersiz üs" verdi. Sözleşme üssü -64..64 ile sınırlıyor; 99 bu sınırın dışında. Yanlış taraf test. Satır `10^50*10^50/(10^50*10^49)` yapıldı (ara değer yine 10^100, sonuç 10), yeni kilitle koşuldu. Eski hüküm: kayit/expression-evaluate/hukum-1-FAIL.json.

## Kapı

GECTI (kritik 0, yüksek 0 açık; orta 4 açık, önceki durumla aynı taban).

## Ajanların raporladığı yorumlar (sözleşmeye kural eklenmedi; usta kararı)

- `decimals` ya da taban için `2.0` gibi tam değerli kayan sayı sözleşmede geçersiz, ama JCS yazımında `2` olduğu için vektör konmadı.
- expression-evaluate: ifadenin başında ve sonunda boşluk kodda geçerli, vektör yok. `2^-1^2` öncelik belirsiz, vektör yok. 10^100'ün kendisi geçerli ("aşarsa").
- Boş yeni sütun adı kodda geçersiz (ortak tablo kuralı).
- percent-change: eski değer sıfır olan satırda da yeni hücre ondalık olmalı.
- linear-system-solve: hem bağımlı hem çelişkili sistem `none`.
- quadratic-solve: a, b, c aynı sütunu gösterebilir (kod kabul ediyor, vektör yok); yuvarlamada eşit görünen iki farklı kök `two_real` kalır.
- number-base-convert: `0x` öneki 34–36 tabanında geçerli rakam olduğu için çelişkili; yalnız 16 tabanında sınandı.
