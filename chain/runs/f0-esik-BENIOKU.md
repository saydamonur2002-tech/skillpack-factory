# F0 modelsiz eşik ölçümü (PAT-150, 11 Aralık 2026)

Eşikler PAT-150'deki 14 Kasım yorumundan, örneklemler 11 Aralık kararından (sales beşlisi ve xlsx beşlisi,
PAT-138). Eşikler değiştirilmedi. Makine: Linux x86_64, kök, cgroup v1, Python 3.12.3.

İki ölçüm turu var, her turda her ölçüm iki kez koştu (ikinci koşu ayrı, sıfırdan kurulmuş `/home/py312-k2`
ortamıyla):

- **1. tur** (`f0-esik-1`, `f0-esik-2`, kod main `c5db280`): ilk tablo.
- **2. tur** (`f0-esik-3`, `f0-esik-4`, kod `f0-esik-olcum` dalı): koşu kaydına CPU ve bellek eklendikten,
  pivot becerisinin iki bağımlılığı kurulduktan ve 3 beceriye dış sınır vakası yazıldıktan sonra. Aşağıdaki
  tablo bu turun sonucudur.

| Eşik | Hedef | Ölçülen | Kanıt | Sonuç |
| --- | --- | --- | --- | --- |
| Katalog | 10 aday, en az 5 kabul edilmiş ve çalışan paket | sales: 10 aday, 5/5 kafeste çalıştı. xlsx: 10 puanlanmış aday, 5/5 çalıştı (pivot artık dahil). Usta onayı sohbette 4 pakete verildi (sales üçlüsü ve xlsx-list-sheet-names, PAT-22); künyelerde `pending`; group-count ve xlsx beşlisi için onay kaydı yok | `f0-esik-3/4/beceri.json` | Koşullu: yalnız onay kaydı eksik |
| Golden testler | Kabul edilen 5 becerinin testlerinin %100'ü; her beceride normal, sınır ve hatalı girdi; bağımsız beklenen | Paket içi: 10 beceride 73/73 vektör (sales 43, xlsx 30). Dış sınır vakaları (`kalite/f0_sinir.py`, beklenen hücre içeriği sözleşmeden elle): sales-xlsx-write 6, xlsx-import-csv 6, xlsx-create-workbook 3, toplam 15/15. Bu üç becerinin her birinde artık normal, sınır ve hatalı var; xlsx-create-workbook'a bağımsız beklenenli bir vaka eklendi. Eksik kalan: xlsx-create-pivot-table'da sınır vakası ve bağımsız kahin yok (4 vektörün hepsi sözleşme kahinli) | `f0-esik-3/4/beceri.json`, `sinir.json` | Koşullu: pivot |
| Tekrarlanabilirlik | Her beceri aynı girdiyle 10/10 aynı | 73 vektör ve 15 sınır vakası × 10 çağrı: hepsi bayt bayt aynı; iki koşu arasında da yanıt özetleri aynı | `f0-esik-3/4/beceri.json`, `sinir.json` | Geçti (10 beceri) |
| Zincir | 3 becerilik CSV → TRY toplam → XLSX, 20/20 doğru | Her koşuda 20/20 ESLESTI; iki turda toplam 80 koşu, hepsinde tek XLSX özeti `bc9bdcf2…` | `f0-esik-*/zincir.json` | Geçti |
| Yanlış girdi | En az 10 negatif test (bozuk JSON, tarih, tip bağlantısı, lisans eksikliği, timeout); sessiz başarı = kritik | Beş türün hepsi testli: `test_f10` bozuk JSON ve plan, olmayan tarih; 17 bozuk plan (tür uyumsuz bağlantılar dahil); `test_kapi` lisans dosyası eksik; `test_f6`/`test_f10` zaman aşımı. Regresyon 185/185 (10 takım, yeni `test_f0` dahil) iki kez; güvenlik kapısı GEÇTİ. Beceri düzeyinde 51 hatalı vektör ve 6 hatalı sınır vakası beklenen hata koduyla döndü; sessiz başarı 0 | `f0-regresyon-3/4`, `f0-esik-3/4` | Geçti |
| Kurulum | Temiz Linux'ta dış geliştirici yönergeyle ≤ 30 dk demo | Bu makinede (cgroup v1) boş kabukta klon → ortam → bağımlılık → doktor → ilk senaryo: 3,1 s ve 2,7 s, ikisi de ESLESTI. GitHub'ın temiz makinelerinde (aşağıda): Ubuntu 26.04'te kurulum 4 s'de tamam, doktor yalnız `cgroup_v1` için SORUN verdi, senaryolar kafes kurulamadığı için `RUNNER_UNAVAILABLE` ile durdu (0/3, sessiz başarı yok). macOS ve Windows'ta `rpds-py` özeti yalnız Linux paketine ait olduğu için kurulum durdu | `f0-kurulum/`, `f0-github/` | Koşullu: desteklenen Linux'ta geçti; GitHub'ın Linux'u cgroup v2; projeye yabancı bir kişiyle denenmedi |
| Kaynak / maliyet | Ücretli harici API çağrısı = 0; her run için CPU, bellek, çıktı boyutu kayıtlı | `run-log.json` artık her adımın ve koşunun CPU süresini, en yüksek belleğini ve çıktı boyutunu yazıyor (`resources`, `test_f0` ile sınanıyor). 40 zincir koşusunun kaydında: işçi CPU 417–560 ms, işçi en yüksek bellek 36,4–36,7 MB, yürütücü CPU 140–178 ms ve yaklaşık 27 MB, çıktı 5 761 bayt, dış çağrı 0 | `f0-esik-3/4/zincir-aylik-satis/*/*/run-log.json` | Geçti |
| İzlenebilirlik | Her pakette repo, commit, lisans, sürüm, test raporu | 10 pakette lisans (MIT + LICENSE), sürüm, test dosyaları var. Upstream 3 pakette repo ve commit künyede; özgün 7 pakette künye kaynağı standart gereği boş, arşiv fabrika deposunda commit'li (60c7375, 5d907d0, 4e21065, 41a7497). Test raporu: bu ölçüm | `f0-esik-*/beceri.json` (`kart`) | Geçti |

## GitHub'da üç işletim sistemi (`f0-github/`)

İş akışı `.github/workflows/f0-kurulum.yml`, yalnız bu dala itişte çalışır. Koşu 48808197851 (`f4954f4`):

| Makine | Ortam (uv venv) | Bağımlılıklar | doktor | Ağsız senaryolar |
| --- | --- | --- | --- | --- |
| Ubuntu 26.04 x86_64, kök | tamam | tamam (özetler tuttu) | SORUN: `cgroup_v1` (sistem cgroup v2); diğerleri TAMAM | 0/3: kafes kurulamadı, `RUNNER_UNAVAILABLE` |
| macOS 26 arm64 | tamam | durdu: `rpds-py` özeti uyuşmadı | 5 SORUN, açıklamalı (işletim sistemi, kök, unshare, cgroup, bağımlılık) | koşmadı: "Kök kullanıcı gerekli" |
| Windows 2025 | tamam | durdu: `rpds-py` özeti uyuşmadı | çöktü: `os.geteuid` Windows'ta yok (AttributeError) | çöktü, aynı neden |

DEMO.md bu üç sonucu zaten "desteklenmez" diye yazıyor; ölçülen sınır budur. İki bulgu: (1) Windows'ta
doktor SORUN listesi yerine çöküyor; (2) GitHub'ın barındırdığı Linux makineleri cgroup v2 olduğundan demo
orada koşamıyor. İlk iki koşu (Python yolu düzeltmeleri) iptal edildi.

## Ölçülemeyen ya da eksik

- **xlsx-create-pivot-table:** artık koşuyor (openpyxl 3.1.5 ve et-xmlfile 2.0.0, künyedeki özetlerle,
  `requirements-pivot.txt`), 4/4 geçti; ama paketinde sınır vakası ve bağımsız kahin yok.
- **Kurulum, dış kişi:** yönergeyi projeye yabancı biri izlemedi.
- **Modelli varyant:** tekrar edilebilirlik ve kurulum eşiği tanımlı değil (PAT-150, 11 Aralık); bu ölçüm modelsiz.

## Yeniden koşmak

```
$PY kalite/f0_esik.py beceri --python $PY --cikti runs/<ad>/beceri.json      # golden + 10x tekrar + kart
$PY kalite/f0_esik.py sinir --python $PY --cikti runs/<ad>/sinir.json        # 3 becerinin dış sınır vakaları
$PY kalite/f0_esik.py zincir --python $PY --kez 20 --cikti runs/<ad>/zincir.json
bash kalite/f0_kurulum.sh /home/<yeni-klon> /home/<yeni-ortam>                # kurulum kronometresi
$PY kalite/regresyon.py --python $PY --cikti runs/<ad>
```

Pivot için işçi ortamına ek olarak: `uv pip install --python $PY --require-hashes --no-deps -r requirements-pivot.txt`.
