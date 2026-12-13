# Sektör 21: Atık yönetimi

Tarih: 2026-12-13. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz).

## Yeni beceriler (0.1.0, hakem PASS, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| ewc-code-validate | 40 | EWC/LoW biçim denetimi ("17 01 01" ya da "170101", sonda "*"), bölüm 01–20, isteğe bağlı izinli kod listesi; kod listesi gömülü değil; geçersiz kod girdiyi düşürmez, satıra invalid yazar |
| cn-ratio-mix | 39 | Karışım başına yaş kütle, nem ve C/N = Σ(m·(1−w)·C)/Σ(m·(1−w)·N); sıfır kütleli karışım geçersiz |
| route-nearest-neighbor | 40 | En yakın komşu sıralaması, düzlem koordinatı; seçim kesin kare uzaklıkla, eşitlikte satır sırası; uzaklık irrasyonel tanımla; 1–500 nokta; optimal rota değildir |

Hakemde FAIL yok. Taramadaki landfill-remaining-life hiçbir uygulamada kullanılmadığı için üretilmedi.

## Zincirler (hepsi GEÇERLİ, completed, xlsx beklenenle ESIT)

021-01 tonaj beyanı, 021-02 geri dönüşüm oranı, 021-03 araç doluluğu, 021-04 atık sınıflandırma, 021-05 kompost C/N,
021-06 atık özeti, 021-07 bertaraf maliyeti, 021-08 kompost (tek karışım), 021-09 toplama rotası, 021-10 oluşum trendi.

Taramadan sapma: 021-06'da group-sum ile group-count sonuçlarını birleştirmek için table-join eklendi (taramadaki sırayla count her gruba 1 yazardı).

## Bozuk veri durdurma

- 021-05 azot 0 → `hesapla`.
- 021-08 nem 100 → `karistir`.
- 021-09 yinelenen nokta kimliği → `rota`.

Kalite kapısı GECTI: 021-01, 021-07, 021-09.

## Açık noktalar

- Tonaj, maliyet, kapasite, C/N, koordinat, eşik ve izinli kod listesi uydurma örnektir. Atık kodları yalnız kimlik; açıklama metni yok.
- 021-01: geçersiz kod satırları boş anahtarla tek grupta toplanıyor. table-group-sum sözleşmesi boş anahtarı açıkça anmıyor; çalışan davranış bu ama sözleşmeye yazılmalı (0.1.1 sorusu). Daha temiz zincir: doğrulamadan sonra table-filter-rows ile invalid satırları ayırmak.
- ewc-code-validate: yıldızsız yazılmış tehlikeli kod izinli liste yoksa "no" çıkar; tehlike bilgisi yalnız yıldıza dayanır.
- table-join sozlesme.md ile tanim.py ondalık denetiminde çelişkili görünüyor (KUDÜS notu); verilerde etkisi yok.
- route-nearest-neighbor yol ağı, kapasite ve zaman penceresi bilmez; düz çizgi uzaklığıdır.
- Kaynak belgeler (2000/532/EC, USDA NRCS, Rosenkrantz ve ark. 1977) ağsız doğrulanamadı.
