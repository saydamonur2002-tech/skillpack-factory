# Sektör 77: Kamu ihale

Tarih: 2026-12-18. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz). Paketler imzasız (usta kararı, 2026-12-15).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, üretim 0, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| tender-threshold-value | 40 (pytest 40 passed) | Yapım işlerinde aşırı düşük teklif sınır değeri: a × YM ≤ T ≤ b × YM geçerli (sınırlar dahil), Tort1 ortalama, σ örneklem standart sapması (n − 1), Tort1 ± σ içindekilerin ortalaması Tort2, C = Tort2 / YM, K üç parçalı (C < c1 ise C; c1 ≤ C ≤ c2 ise (pC − C² − q)/(C + r); C > c2 ise 1), SD = K × Tort2 / (C × N). Bütün katsayılar istekte (`lower_ratio`, `upper_ratio`, `n_coefficient`, `k_rule` {c_lower, c_upper, p, q, r}); beceriye gömülü olan yalnız K'nın üç parçalı biçimi. σ hiç sayı olarak hesaplanmaz, üyelik (n − 1)·d² ≤ S ile kesin; σ kümesinin n ≥ 2 iken boş olamayacağı sözleşmede kanıtlı. Çıkış: girdi tablosu + her satırda aynı yuvarlanmış SD + işaret (T < kesin SD ise düşük etiket; T = SD diğer etiket; aralık dışı teklifler hesaba girmez ama işaretlenir). n < 2, K ≤ 0, 32 basamağı aşan SD geçersiz. Kaynak: yapım işleri aşırı düşük teklif sınır değeri yöntemi (atıf bellekten, doğrulanmadı; yürürlükteki mevzuatla karşılaştırılmalı) |

Katalogda bu sektöre ayrılmış domestic-price-advantage bu on zincirin hiçbirinde kullanılmadı, üretilmedi.

## Zincirler

077-01 aşırı düşük teklif sınır değeri, 077-02 teklif değerlendirme, 077-03 e-ihale sıralaması, 077-04 sözleşme süresi, 077-05 teklif puan sıralaması, 077-06 ihale yönetimi, 077-07 kamu alımları analizi, 077-08 satın alma talep yönetimi, 077-09 ihale takvimi, 077-10 kırmızı bayrak analizi: GEÇERLİ, completed, xlsx beklenenle ESIT (10/10).

077-01'de katsayılar bellekten (a 0.40, b 1.20, N 1.00, c1 0.60, c2 1.00, p 3.2, q 0.6, r 1.6): 9 teklifin 7'si geçerli, biri σ kümesi dışında, C = 131/160 orta formülde, SD = 76780000/43 ≈ 1785581.40; sınır altında iki teklif.

Taramadan sapma ve veri tasarımı notları:
- 077-02'de çarpım becerisi zincirde olmadığı için veride birim fiyat yerine kalem tutarı verildi; table-join kalem listesi süzgeci işi görüyor, listede olmayan kalem sessizce düşüyor.
- 077-06 ve 077-09'da table-sort-rows'ta tarih türü yok; YYYY-MM-DD metin sırası kullanıldı.
- 077-10'da table-threshold-flag etiketleri sabit (low/ok/high), Türkçe etiket verilemiyor.

## Bozuk veri durdurma

- 077-01 teklif "0" (> 0 değil) → `sinir` (tender-threshold-value).
- 077-01 teklif "2760000TL" (ondalık değil) → `sinir`.
- 077-01 tek teklifli tablo (n < 2) → `sinir`.

Kalite kapısı GECTI (runs/077-kapi; yeni dosyalar git dizinine eklendikten sonra). Açık dört orta bulgu önceki sektörlerden; yeni bulgu yok.

## Açık noktalar (usta kararı)

- tender-threshold-value formülü ve örnek katsayıları bellekten yazıldı; yürürlükteki mevzuatla (σ paydası, K formülü, N değerleri, aralık oranları) karşılaştırılmadı. Katsayılar istekte olduğu için yanlış bir değer beceriyi değil isteği değiştirir, ama K'nın üç parçalı biçimi gömülü.
- Orta parçada K > 1 çıkması sözleşmede sınırlanmıyor (KUDÜS r = 0 vektörüyle sınadı).
- Hizmet alımı formülü, yerli malı fiyat avantajı ve ekonomik açıdan en avantajlı teklif puanlaması kapsam dışı.
- İç birleştirmede sessiz düşme 077-02'de sürüyor.
- Hiçbir çıktı resmî ihale kararı, hukuki görüş, teklif tavsiyesi ya da usulsüzlük tespiti değildir; katsayılar, eşikler, süreler ve tutarlar uydurma ya da bellekten alınmış örnektir.
