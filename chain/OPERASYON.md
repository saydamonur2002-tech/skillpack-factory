# Beceri Fabrikası işletim ve bakım yönergesi (F13, PAT-64)

Taslak, 15 Aralık 2026. Prototip (`skillchain.sunucu`, yalnız geri döngü adresi, TLS yok) içindir; sürekli hizmet için
değil. Adımların denendiği yer parantez içinde: `runs/f13-isletim/` ve `runs/f13-yuk/`. Usta kararı bekleyen yerler
**Karar** diye işaretli.

## 1. Durum nerede tutulur

| Ne | Nerede | Git'te mi | Kaybolursa |
| --- | --- | --- | --- |
| Kod, katalog arşivleri, planlar, fikstürler, usta kayıtları (`onay/usta/`), fabrika kayıtları | depo | evet | GitHub'dan yeniden alınır |
| İşçi Python ortamı | `/home/py312` | hayır | `requirements-runtime.txt` ile aynı özetlerle yeniden kurulur (DEMO.md adım 2) |
| Erişim anahtarlarının özetleri | `--kimlikler` dosyası (ör. `/guvenli/kimlikler.json`, 0600) | hayır, girmemeli | anahtarlar yeniden üretilip kullanıcılara verilir |
| Koşu çıktıları ve kayıtları | `--veri` dizini, koşu başına bir dizin (`run-log.json`, XLSX, toplamlar) | hayır | müşteri çıktısı kaybolur |
| Sunucunun koşu listesi | yalnız bellekte | hayır | her yeniden başlatmada kaybolur (eski koşu 404) |

## 2. Yedekleme

- Depo: GitHub uzak deposu birincil kopyadır. Usta onaylı her durum `main`'e birleştirilmiş olmalı.
- Günlük: kimlik dosyası ve veri dizini tek arşive, yanına SHA-256:

```
tar -czf yedek-$(date -u +%Y%m%d).tar.gz /guvenli/kimlikler.json /guvenli/kosular
sha256sum yedek-*.tar.gz > yedek-$(date -u +%Y%m%d).sha256
```

- Geri yükleme: boş dizine aç, `diff -r` ile denetle, sunucuyu geri yüklenen yollarla başlat, `/v1/saglik` ve bir yeni koşu.
  Denendi: 3 738 koşuluk veri ve kimlik dosyası bayt bayt döndü, eski anahtar çalıştı, yeni koşu aynı özeti verdi
  (`runs/f13-isletim/yedek-geri-yukleme.txt`). Eski koşular API'de görünmez, dosyalardan okunur.
- **Karar:** yedeğin nerede tutulacağı (bu makine dışı bir yer) ve kaç gün geriye saklanacağı.

## 3. Kayıt (log) saklama

- Her koşu kendi dizinine `run-log.json` yazar; sırlar maskelenir (F6). Sunucunun ayrı bir erişim günlüğü dosyası yok.
- Ölçülen büyüme: koşu başına ~14,5 KB, 3 dosya; tam yükte günde ~2,6 GB (`runs/f13-yuk/BENIOKU.md`).
- Kod bugün hiçbir koşu dizinini silmiyor. Elle temizlik, yedek alındıktan sonra:

```
find /guvenli/kosular -mindepth 1 -maxdepth 1 -type d -mtime +7 -print   # önce listele
```

- **Karar (Sydm, 18 Aralık 2026):** koşu dizinleri 7 gün saklanır. Silme komutu henüz yazılmadı.

## 4. Güncelleme ve bağımlılık yamaları

Sıra her zaman aynı; bir adım düşerse sunucu eski sürümde kalır.

1. Yeni sürümü ayrı bir klona al (çalışan klona dokunma).
2. Bağımlılık değiştiyse `requirements-runtime.txt`'i yeni sürüm ve özetle güncelle; `uv pip install --require-hashes`.
   Bu dosya altın listesindedir, regresyon değişikliği yakalar; yeni sürüm usta onayı ister.
3. `$PY demo/demo.py doktor` → hepsi TAMAM.
4. `$PY kalite/regresyon.py --python $PY --cikti runs/<ad>` → karar GEÇTİ, kapı GEÇTİ. Bu makinede 148 s sürdü.
5. Sunucuyu yeni klondan başlat, `/v1/saglik`, bir örnek koşu, özet beklenenle aynı.

Bulgu (15 Aralık, main `a82948f`): regresyon KALDI. 10 takımın 9'u geçti; güvenlik kapısı GEÇTİ. Düşen tek test
`test_kapi.test_gercek_depo_istisnalarla_gecer`: katalogda 12 arşiv bekliyor, sektör çalışmasından sonra 96 var
(`runs/f13-isletim/regresyon/log/test_kapi.log`). Kapı 96 arşivin hepsini taradı ve geçti; düşen şey testteki sabit sayı.
Bu düzeltilene kadar 4. adım her güncellemede KALDI der.

## 5. İzleme

| Ne | Nasıl | Eşik |
| --- | --- | --- |
| Sunucu ayakta, yalıtım geçti | `GET /v1/saglik` → `durum: hazir`, `yalitim_gecti: true` | değilse olay (bkz. 6) |
| Sunucu belleği | `grep VmRSS /proc/<pid>/status` | koşu başına ~28,5 KB artar; **Karar:** yeniden başlatma eşiği |
| Disk | `df` ve veri dizini boyutu | koşu başına ~14,5 KB |
| Ortam | günde bir `demo.py doktor` | hepsi TAMAM |
| Doğruluk | günde bir `demo.py calistir --hepsi` | 3/3 eşleşti, özetler `bc9bdcf2…`, `9fbba4fc…` |

## 6. Olay müdahalesi

| Belirti | Ne yapmalı |
| --- | --- |
| `503 YALITIM_YOK` ya da doktor `kafesli_cagri` SORUN | Sunucu koşu kabul etmez; koşu yapılmaz. `kalite/kafes_tani.py` ile hangi denetimin tuttuğuna bak, ortamı düzelt, sunucuyu yeniden başlat |
| `429 KUYRUK_DOLU` | Kişi başı 4 ya da kuyruk 8 dolu; istemci bekleyip yeniden denemeli. Sürekli oluyorsa yük işçi sayısını aşıyor |
| Bellek eşiği aşıldı | Yedek al, sunucuyu yeniden başlat. Eski koşular API'den düşer, dosyaları kalır |
| Disk doluyor | Yedek al, saklama süresi dışındaki koşu dizinlerini sil (bkz. 3) |
| Bir koşu `basarisiz` | `run-log.json` durduğu adımı ve hata kodunu yazar; DEMO.md Hata giderme tablosu |
| Anahtar sızdı | `kimlikler.json`'dan o kaydı sil, sunucuyu yeniden başlat, yeni anahtar üret (`anahtar-ekle`) |
| Çıktı özeti beklenenden farklı | Sunucuyu durdur, son güncellemeyi geri al (bkz. 7), regresyon |

## 7. Geri alma

Plan dosyaları beceri arşivlerini SHA-256 özetiyle sabitler; eski sürüm aynı arşivleri çağırır.

```
git clone https://github.com/saydamonur2002-tech/skillpack-factory eski && cd eski && git checkout <önceki commit>
cd chain && $PY demo/demo.py doktor && $PY demo/demo.py calistir --hepsi
```

Denendi: `c093098` (sektör çalışmasından önce) ve `a82948f` (şimdiki main) aynı ortamla koştu; ikisinde de 3/3 eşleşti ve
XLSX ve toplam dosyalarının özetleri bayt bayt aynı (`runs/f13-isletim/geri-alma/`). Bağımlılık listesi iki sürümde aynı.
Bağımlılığı farklı bir sürüme geri dönülürse 4. bölümün 2. adımı eski listeyle yapılır.

## 8. Sorumluluk listesi

| İş | Kim |
| --- | --- |
| Usta onayı: yeni beceri, yeni bağımlılık sürümü, `main`'e birleştirme | Sydm |
| Saklama süresi, yedek yeri, bellek eşiği kararları | Sydm (bekliyor) |
| Günlük yedek, izleme, yeniden başlatma | Atanmadı: şu an projede Sydm'den başka kişi yok |
| Güncelleme hazırlığı, regresyon, ölçüm | Claude, oturum içinde; sürekli açık bir süreç değildir, 24/7 izleme yapamaz |
| Olayda ilk müdahale | Atanmadı |
