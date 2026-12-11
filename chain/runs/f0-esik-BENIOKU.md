# F0 modelsiz eşik ölçümü (PAT-150, 11 Aralık 2026)

Eşikler PAT-150'deki 14 Kasım yorumundan, örneklemler 11 Aralık kararından (sales beşlisi ve xlsx beşlisi,
PAT-138). Eşikler değiştirilmedi. Her ölçüm iki kez koştu; ikinci koşu ayrı, sıfırdan kurulmuş bir Python
ortamıyla (`/home/py312-k2`). Makine: Linux x86_64, kök, cgroup v1, Python 3.12.3, depo main `c5db280`.

| Eşik | Hedef | Ölçülen | Kanıt | Sonuç |
| --- | --- | --- | --- | --- |
| Katalog | 10 aday, en az 5 kabul edilmiş ve çalışan paket | sales: 10 aday, 5/5 kafeste çalıştı. Usta onayı sohbette 4 pakete verildi (künyelerde `pending`); group-count için onay kaydı yok. xlsx: 10 puanlanmış aday, 4/5 çalıştı; pivot çalışmadı (aşağıda), onay yok | `f0-esik-*/beceri.json` | Koşullu |
| Golden testler | Kabul edilen 5 becerinin testlerinin %100'ü; her beceride normal, sınır ve hatalı girdi; bağımsız beklenen | sales 43/43, xlsx 26/26 (4 beceri). Sınır vakası olmayanlar: sales-xlsx-write, xlsx-import-csv, xlsx-create-workbook. Bağımsız kahini olmayan: xlsx-create-workbook | `f0-esik-*/beceri.json` | Koşullu |
| Tekrarlanabilirlik | Her beceri aynı girdiyle 10/10 aynı | 69 vektör × 10 çağrı: hepsi bayt bayt aynı; iki koşu arasında da 69/69 aynı yanıt özeti | `f0-esik-*/beceri.json` | Geçti (9 beceri) |
| Zincir | 3 becerilik CSV → TRY toplam → XLSX, 20/20 doğru | 20/20 ESLESTI, iki koşuda; 40 koşunun hepsinde tek XLSX özeti `bc9bdcf2…` | `f0-esik-*/zincir.json` | Geçti |
| Yanlış girdi | En az 10 negatif test (bozuk JSON, tarih, tip bağlantısı, lisans eksikliği, timeout); sessiz başarı = kritik | Beş türün hepsi testli: `test_f10` bozuk JSON ve plan, olmayan tarih; 17 bozuk plan (tür uyumsuz bağlantılar dahil); `test_kapi` lisans dosyası eksik; `test_f6`/`test_f10` zaman aşımı. Regresyon 177/177 iki kez. Beceri düzeyinde 48 hatalı vektör beklenen hata koduyla döndü; sessiz başarı 0 | `f0-regresyon-*`, `f0-esik-*/beceri.json` | Geçti |
| Kurulum | Temiz Linux'ta dış geliştirici yönergeyle ≤ 30 dk demo | Boş kabukta (`env -i`) klon → ortam → bağımlılık (önbelleksiz) → doktor → ilk senaryo: 3,1 s ve 2,7 s, ikisi de ESLESTI | `f0-kurulum/`, `../kalite/f0_kurulum.sh` | Koşullu: makine süresi; projeye yabancı bir kişiyle denenmedi |
| Kaynak / maliyet | Ücretli harici API çağrısı = 0; her run için CPU, bellek, çıktı boyutu kayıtlı | Ücretli çağrı 0 (40 zincir koşusunda servis çağrısı yok). Dışarıdan ölçüldü: zincir başına CPU 0,88–1,01 s, en yüksek RSS yaklaşık 36 MB, çıktı 18 733 bayt. `run-log.json` çıktı boyutunu yazıyor, CPU ve belleği yazmıyor | `f0-esik-*/zincir.json` | Kaldı (kayıt eksik) |
| İzlenebilirlik | Her pakette repo, commit, lisans, sürüm, test raporu | 10 pakette lisans (MIT + LICENSE), sürüm, test dosyaları var. Upstream 3 pakette repo ve commit künyede; özgün 7 pakette künye kaynağı standart gereği boş, arşiv fabrika deposunda commit'li (60c7375, 5d907d0, 4e21065, 41a7497). Test raporu: bu ölçüm | `f0-esik-*/beceri.json` (`kart`) | Geçti |

## Ölçülemeyen

- **xlsx-create-pivot-table:** künye openpyxl 3.1.5 ve et-xmlfile 2.0.0 istiyor (paketin içinde wheel olarak).
  Runner bağımlılıkları işçi ortamında arar; bu iki paket `requirements-runtime.txt`'te yok. Ölçmek için yeni
  paket kurulumu gerekir; onay alınmadan kurulmadı. Runner `RUNNER_UNAVAILABLE` verdi.
- **Modelli varyant:** tekrar edilebilirlik ve kurulum eşiği tanımlı değil (PAT-150, 11 Aralık); bu ölçüm modelsiz.

## Yeniden koşmak

```
$PY kalite/f0_esik.py beceri --python $PY --cikti runs/<ad>/beceri.json      # golden + 10x tekrar + kart
$PY kalite/f0_esik.py zincir --python $PY --kez 20 --cikti runs/<ad>/zincir.json
bash kalite/f0_kurulum.sh /home/<yeni-klon> /home/<yeni-ortam>                # kurulum kronometresi
$PY kalite/regresyon.py --python $PY --cikti runs/<ad>
```
