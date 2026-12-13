# Sektör 31: Bitkisel üretim

Tarih: 2026-12-13. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| fertilizer-npk-requirement | 40 | Gübre = hedef saf besin / içerik oranı (0 < oran ≤ 1, yüzde değil); tek besin, tek gübre; oksit–element dönüşümü yok; alan çarpanı zincirde ayrı adım; half_up |
| lime-requirement | 40 | İhtiyaç = max(0, hedef pH − mevcut pH) × tampon / etkinlik; pH 0–14; tampon ≥ 0; etkinlik 0 < e ≤ 1 zorunlu parametre; half_up |
| spray-tank-mix | 40 | Su = alan × hacim; tank = ⌈su / tank hacmi⌉ (kesin sudan); dolu tank ürünü = doz × tank / hacim; son tank ürünü ayrı; sıfır alan geçerli, sıfır hacim ve sıfır tank geçersiz; çıktılar bağımsız yuvarlanır |

## Zincirler (hepsi GEÇERLİ, completed, xlsx beklenenle ESIT)

031-01 gübre ihtiyacı, 031-02 parsel verimi, 031-03 tank karışımı, 031-04 verim eğilimi (regresyon), 031-05 hasat takvimi,
031-06 parsel alanı (koordinat), 031-07 toprak sınıfı (join), 031-08 hastalık kaydı, 031-09 kireç ihtiyacı, 031-10 ekim alanı özeti.

Taramadan sapma:
- 031-02: ikinci table-column-divide eklendi (kg → ton için /1000, sonra ton / da); çarpma listede yok.
- 031-04: x olarak yıl yerine sezon sıra no; "tahmin" gözlenen sezonların doğru üzerindeki değeri, yeni yıl tahmini sözleşmede yok.
- 031-07: iki csv girdisi.

## Bozuk veri durdurma

- 031-01 içerik oranı 46 (yüzde yazımı) → `hesapla`.
- 031-03 püskürtme hacmi 0 → `karisim`.
- 031-09 pH 15 → `kirec`.

Kalite kapısı GECTI: 031-01, 031-03, 031-09.

## Açık noktalar (usta kararı)

- linear-regression-baseline yeni x için tahmin vermiyor; "verim tahmini" app'i yalnız uydurulmuş değerlerle karşılanıyor. Tahmin becerisi istenir mi?
- fertilizer-npk-requirement besin adını okumuyor; P2O5/P ve K2O/K tutarlılığı çağırana kalıyor.
- spray-tank-mix doz birimini okumuyor (L/da ile kg/da ayırt edilmez).
- table-column-divide sıfır sonucu "0.000" yazıyor (tanım vektörü ile tutarlı); sözleşme cümlesi iki türlü okunabiliyor.
- Kaynaklar (USDA NRCS, US EPA) çevrimdışı doğrulanamadı.
- Bütün parsel, verim, içerik, doz, pH, tampon, koordinat, hastalık ve tarih verileri uydurma örnektir; etiket ya da tavsiye tablosu değeri kullanılmadı; çiftçi adı yerine kod kullanıldı.
