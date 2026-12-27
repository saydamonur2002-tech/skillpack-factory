# Copilot'suz otomasyon üretimi

Bu hat mevcut ikinci fabrikanın (`fabrika.otomasyon.uret`) ve kabul
yürütücüsünün (`fabrika.otomasyon.kabul`) GitHub Actions üzerinden
çağrılmasıdır. Codex/Copilot/LLM çağrısı yoktur; yeni reçete tasarlamaz,
mevcut becerileri değiştirmez veya otomatik olarak yayınlamaz.

## Başlatma

- `automation/copilot-free` deneme dalında ilgili dosya değişikliği:
  241 görev için plan üretimi + 13 regresyon testi + 1.10/1.11 gerçek Runner pilotu.
- `automation/full-acceptance` dalında ilgili dosya değişikliği: tüm hazır
  planların gerçek Runner kabulü; yalnız tüm kabul başarılı olunca üçüncü
  deterministik üretim ve kabul raporuyla birlikte ayrı kabul artefaktı.
- Ana dala alınırsa ilgili kaynak, arşiv ya da reçete değişikliğinde tüm
  hazır planlar üretilir ve tam Runner kabulü çalışır.
- Ana dala alındığında Actions → **Otomasyon fabrikası (Copilot gerektirmez)** →
  **Run workflow** ile `full`, `pilot` veya `plans-only` seçilebilir.
  `plans-only` gerçek Runner kabulü değildir.

## Çıktılar

1. `otomasyon-plans-<commit>`: doğrulanmış plan JSON'ları ve tüm görevleri
   kapsayan `report.json` (koordinatör, durum ve plan özeti).
2. `otomasyon-acceptance-<commit>`: gerçek Runner kabul raporu (pilot veya tam).
   İşçi kafesi 19/19 denetimi sağlamazsa kabul başarısız olur; yalıtımsız çalışmaz.
   Kabul hatalarında mevcut rapor teşhis amaçlı toplanır.
3. `otomasyon-accepted-<commit>`: yalnız `full` kabul başarılı olduktan sonra
   yeniden üretilen ve ilk üretimle bayt bayt karşılaştırılan planlar, kapsam
   raporu ve kabul raporu. Pilot ve plans-only koşuları bu artefaktı üretmez.

Planlar farklı Python hash seed'leri ile iki ayrı dizinde üretilir, bayt bayt
karşılaştırılır; rapordaki SHA-256 değerleri dosyalarla doğrulanır.
Artefaktlar 7 günlük saklama süresiyle koşuya bağlıdır. Kaynak kod
değiştirilmez, commit, merge veya release yapılmaz. Plan artefaktının bulunması
Runner kabulünün başarılı olduğu anlamına gelmez; koşu ve kabul raporu kontrol edilir.

## Mevcut sınır

27 Aralık 2026 kaynak anlık görüntüsünde 221 reçete ve 20 reçete bekleyen görev
vardır. Mevcut regresyon testlerinde bu sayılar sabit beklentidir; reçeteler
eklendiğinde ilgili test beklentileri de bilinçli güncellenmelidir.
`recipe_required` satırları raporlanır, beceri veya reçete tahmin edilmez;
`blocked` üretimi başarısız yapar. Linear entegrasyonu mevcut depo indeksini
kullanır (canlı API senkronizasyonu değildir). SP09/Usta/Hakem yayın onayı
bu hattın kapsamına girmez. Paket veya plan çalıştırma yetkileri değişmez.

GitHub-hosted Linux Runner kullanılır; Copilot AI kotası tüketilmez.
İşçi kurulumunda kilitli Python bağımlılıkları gerekirse ağdan alınır;
işlev yürütmesi mevcut Runner kafesinde ağsızdır.
