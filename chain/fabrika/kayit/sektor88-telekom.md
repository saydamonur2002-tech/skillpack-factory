# Sektör 88: Telekom

- Tarih: 2026-12-18
- Dal: katalog-100-sektor
- Roller: Tasarım (sözleşme), KUDÜS (vektör, perform görmeden), BABİL (perform, tanım görmeden), hakem, zincir yazarı (iki ayrı ajan: 01–05, 06–10), kapı.
- Paketler imzasız (usta-1 kararı).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, üretim 0, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| cdr-billing-rounding | 40 | Süre (tam sayı saniye metni) ve dakika ücreti satırdan; istekte ilk dilim ve artım (1–3600) ve decimals. Süre 0 → 0; 0 < s ≤ F → F; aksi halde F + ⌈(s − F)/I⌉·I. Ücret = ücretlenen/60 × dakika ücreti, kesin kesir, half_up, her aramada ayrı. `60.0`, `007`, `-0` süre geçersiz. Bağlantı ücreti, gün içi tarife ve vergi kapsam dışı. Kaynak: sektörde yaygın "ilk dilim/artım" gösterimi; dış standarda dayanmıyor, özgün tanım. |
| erlang-b-channels | 40 | Trafik A ve hedef bloklama satırdan (0 < A ≤ 1000, 0 < hedef < 1). B(N, A) ≤ hedef olan en küçük N, eşitlik kabul; I(n) = 1 + n·I(n−1)/A özyinelemesi tamsayıyla. Çıktı kanal sayısı ve o kanaldaki bloklama (decimals, half_up). En kötü durum N = 1172; N ≤ 2000 koruması geçerli girdiyle tetiklenmez. Erlang C kapsam dışı. Kaynak: Erlang 1917; ITU-T E.520 (atıf bellekten, doğrulanmadı). |
| imei-luhn-check | 40 | Denetleyici: yalnız tire ve U+0020 silinir, yalnız 15 ASCII rakam ve tutan Luhn hanesi geçerli; 14 ve 16 hane (IMEISV) geçersiz etiket. Bozuk IMEI satır etiketi olur, girdiyi geçersiz yapmaz. İsteğe bağlı normalize ve TAC sütunları (geçersizde boş). TAC'ın gerçek üreticiye ait olduğu denetlenmez. Örnek IMEI'ler uydurma (TAC 01, 99, 00). Kaynak: 3GPP TS 23.003, ISO/IEC 7812-1 (atıf bellekten, doğrulanmadı). |
| link-budget | 39 | FSPL = 20·log10(d_km·f_MHz) + 32.44 (K sabit, istek alanı değil; tam c ile 32.45 çıkar, yaygın 32.44 seçildi). Alınan güç = Pt + Gt + Gr − FSPL − ek kayıp; duyarlılık verilirse pay. Çıktı her zaman 2 basamak; dB girdileri en çok 2, f ve d en çok 4 kesir basamaklı. Logaritma yaklaşık hesaplanmaz: m, p^4000 ile 10^k·q^4000 tamsayı karşılaştırmasıyla kesin bulunur. Atmosfer, yağmur, Fresnel kapsam dışı. Kaynak: Friis 1946; ITU-R P.525 (atıf bellekten, doğrulanmadı). |

## Zincirler

| Uygulama | Zincir | Sonuç |
|---|---|---|
| 088-01 CDR faturalama | oku → cdr-billing-rounding (60/60) → group-sum [abone] → xlsx | ESIT |
| 088-02 Telekom fatura | oku → cdr-billing-rounding (30/6) → group-sum [abone, cagri_turu] → xlsx | ESIT |
| 088-03 Baz istasyonu trafiği | oku → timestamp-to-shift (A/B/C, C gece yarısını aşar) → group-sum → xlsx | ESIT |
| 088-04 Erlang B kanal ihtiyacı | oku → erlang-b-channels → xlsx | ESIT |
| 088-05 Abone kohort | oku → cohort-retention → xlsx | ESIT |
| 088-06 IMEI kontrol hanesi | oku → imei-luhn-check → xlsx | ESIT |
| 088-07 ARPU | oku → (group-sum [segment] ∥ group-count [segment]) → join → divide → xlsx | ESIT |
| 088-08 Link bütçesi | oku → link-budget → xlsx | ESIT |
| 088-09 Arıza giderme süresi | oku → date-diff-days → bucketize (1, 3, 7) → group-count → xlsx | ESIT |
| 088-10 Numara taşıma süresi | oku → date-diff-days → threshold-flag (upper 6) → xlsx | ESIT |

Sapma ve veri notları:
- 088-02: yuvarlama her aramada ayrı; toplam yuvarlanmış ücretlerin toplamı.
- 088-05: katalog "kayıp oranı" diyor; cohort-retention elde tutma veriyor, kayıp = 1 − elde tutma açıklamada, kayıp sütunu yok.
- 088-06: 16 haneli IMEISV satırı konmadı (redact.py kart desenine uyuyor).
- 088-07: katalogdaki group-sum → group-count sırası kurulamaz; iki dal ve table-join (katalogda olmayan ek adım).
- 088-08: d·f < 1 durumu veride yok.
- Veriler uydurma; çıktılar fatura, tarife taahhüdü, şebeke planlama onayı, cihaz kayıt sorgusu, SLA ya da mühendislik onayı değildir.

## Bozuk veri durdurma

| Uygulama | Bozulan hücre | Durduğu adım |
|---|---|---|
| 088-01 | C-12 süre 45 → 45.0 | ucretle (cdr-billing-rounding) |
| 088-04 | BZ-14 hedef 0.4 → 1 | kanal (erlang-b-channels) |
| 088-08 | BZ-14 Pt 43 → 43.125 (3 kesir basamağı) | butce (link-budget) |
| 088-06 | AB-12 IMEI kontrol hanesi 5 → 6 | durmadı (tasarım gereği): koşu tamamlandı, satır "geçersiz", normalize ve TAC boş |

Kapı: GECTI, orta açık 4 (taban: titration-calc ×2, benford-first-digit ×2), yeni bulgu yok; 15 haneli uydurma IMEI'ler kapı desenlerine takılmadı.

## Açık noktalar (usta kararı)

- Kaynaklar bellekten, doğrulanmadı; cdr-billing-rounding dış standarda dayanmıyor.
- link-budget: K = 32.44 seçimi (32.45 de yaygın); sözleşmedeki "m tektir" cümlesi yanlış (m çift olabilir), hesabı etkilemiyor (m = ⌈e/2⌉); altı adlı girdi durumu sözleşme metninde geçmiyor; çıktı basamağı sabit 2.
- erlang-b-channels: decimals 0 iken bloklama "1" yazılabiliyor (hedef 0.5 için B = 1/2); satır sayısı sınırı yok, her satır en kötü 1172 adım.
- imei-luhn-check: hücre içeriği hiçbir zaman zinciri durdurmuyor; IMEISV ayrı biçim değil.
- cdr-billing-rounding: ücret hücresinde sondaki satır sonu ve Unicode normalleştirme sözleşmede açık değil.
- Ad kuralları: "yalnız boşluk" bu sektörde `str.isspace()` ile (U+00A0 ve U+3000 dahil), Sektör 87'de yalnız dört karakterle uygulandı; beceriler arası tutarsızlık.
- cohort-retention kayıp vermiyor (088-05); group-count'tan sonra group-sum yok (088-07 dal + join); timestamp-to-shift 00:00 bitişli vardiya kuralı açık değil.
