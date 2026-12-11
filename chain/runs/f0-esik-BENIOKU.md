# F0 modelsiz eşik ölçümü (PAT-150, 11 Aralık 2026)

Eşikler PAT-150'deki 14 Kasım yorumundan, örneklemler 11 Aralık kararından (sales beşlisi ve xlsx beşlisi,
PAT-138). Eşikler değiştirilmedi. Makine: Linux x86_64, kök, cgroup v1, Python 3.12.3; 3. turda ayrıca GitHub Ubuntu 26.04 (cgroup v2).

İki ölçüm turu var, her turda her ölçüm iki kez koştu (ikinci koşu ayrı, sıfırdan kurulmuş `/home/py312-k2`
ortamıyla):

- **1. tur** (`f0-esik-1`, `f0-esik-2`, kod main `c5db280`): ilk tablo.
- **2. tur** (`f0-esik-3`, `f0-esik-4`, kod `f0-esik-olcum` dalı): koşu kaydına CPU ve bellek eklendikten,
  pivot becerisinin iki bağımlılığı kurulduktan ve 3 beceriye dış sınır vakası yazıldıktan sonra.
- **3. tur, Linux kurulumu ve usta onayı** (`f0-kurulum-2`, `f0-github-linux`, `f0-regresyon-5`, kod `a441e67`): kafese
  cgroup v2 desteği eklendikten sonra kurulum eşiği yeniden ölçüldü: bu makinede (cgroup v1) iki kez, GitHub'ın
  temiz Ubuntu 26.04 makinesinde (cgroup v2) iki ayrı koşuda. macOS ve Windows sonraya ertelendi (Sydm, 11
  Aralık); o iş `platform-macos-windows` dalında ve bitmedi. Aynı gün usta onayı 10 paket için dış kayda
  yazıldı ve `kalite/f0_esik.py onay` ile iki kez denetlendi (`f0-esik-5`, `f0-esik-6`).

Aşağıdaki tablo 2. ve 3. turun sonucudur.

| Eşik | Hedef | Ölçülen | Kanıt | Sonuç |
| --- | --- | --- | --- | --- |
| Katalog | 10 aday, en az 5 kabul edilmiş ve çalışan paket | sales: 10 aday, 5/5 kafeste çalıştı. xlsx: 10 puanlanmış aday, 5/5 çalıştı (pivot dahil). Usta onayı: Sydm 11 Aralık'ta sohbette 10 paketin tamamını onayladı; her biri için arşiv özetine bağlı §9.2 dış usta kaydı yazıldı (`chain/onay/usta/`), denetim iki kez 10/10. Künyeler standart gereği `pending` kalır | `f0-esik-3/4/beceri.json`, `f0-esik-5/6/onay.json` | Geçti (onay kayıtları imzasız; SP09 yayın imzası ayrı iş) |
| Golden testler | Kabul edilen 5 becerinin testlerinin %100'ü; her beceride normal, sınır ve hatalı girdi; bağımsız beklenen | Paket içi: 10 beceride 73/73 vektör (sales 43, xlsx 30). Dış sınır vakaları (`kalite/f0_sinir.py`, beklenen hücre içeriği sözleşmeden elle): sales-xlsx-write 6, xlsx-import-csv 6, xlsx-create-workbook 3, toplam 15/15. Bu üç becerinin her birinde artık normal, sınır ve hatalı var; xlsx-create-workbook'a bağımsız beklenenli bir vaka eklendi. Eksik kalan: xlsx-create-pivot-table'da sınır vakası ve bağımsız kahin yok (4 vektörün hepsi sözleşme kahinli) | `f0-esik-3/4/beceri.json`, `sinir.json` | Koşullu: pivot |
| Tekrarlanabilirlik | Her beceri aynı girdiyle 10/10 aynı | 73 vektör ve 15 sınır vakası × 10 çağrı: hepsi bayt bayt aynı; iki koşu arasında da yanıt özetleri aynı | `f0-esik-3/4/beceri.json`, `sinir.json` | Geçti (10 beceri) |
| Zincir | 3 becerilik CSV → TRY toplam → XLSX, 20/20 doğru | Her koşuda 20/20 ESLESTI; bu makinede iki turda 80 koşu, GitHub Ubuntu'da (cgroup v2) 40 koşu; hepsinde tek XLSX özeti `bc9bdcf2…` | `f0-esik-*/zincir.json`, `f0-github-linux/` | Geçti |
| Yanlış girdi | En az 10 negatif test (bozuk JSON, tarih, tip bağlantısı, lisans eksikliği, timeout); sessiz başarı = kritik | Beş türün hepsi testli: `test_f10` bozuk JSON ve plan, olmayan tarih; 17 bozuk plan (tür uyumsuz bağlantılar dahil); `test_kapi` lisans dosyası eksik; `test_f6`/`test_f10` zaman aşımı. Regresyon 190/190 (10 takım, yeni `test_f0` dahil): bu makinede ve GitHub Ubuntu'da ikişer kez; usta kaydı testleri eklenince bu makinede 194/194 (`f0-regresyon-7`); güvenlik kapısı GEÇTİ. Beceri düzeyinde 51 hatalı vektör ve 6 hatalı sınır vakası beklenen hata koduyla döndü; sessiz başarı 0 | `f0-regresyon-3/4/7`, `f0-esik-3/4` | Geçti |
| Kurulum | Temiz Linux'ta dış geliştirici yönergeyle ≤ 30 dk demo | Bu makinede (cgroup v1, sistem Python 3.12.3) boş kabukta klon → ortam → bağımlılık → doktor → ilk senaryo: 2,8 s ve 2,6 s, ikisi de ESLESTI (uv önbelleği sıcak). GitHub'ın temiz Ubuntu 26.04 makinesinde (cgroup v2, uv'nin Python 3.12.13'ü, önbellek soğuk): depoyu alıştan doktor ve 3 senaryonun bitişine 11 s ve 10 s; ikisinde de doktor tamamen TAMAM, 3/3 senaryo iki kez, zincir 20/20, regresyon 190/190 | `f0-kurulum-2/`, `f0-github-linux/` | Geçti (Linux, cgroup v1 ve v2). Projeye yabancı bir kişiyle denenmedi; macOS ve Windows sonraya ertelendi |
| Kaynak / maliyet | Ücretli harici API çağrısı = 0; her run için CPU, bellek, çıktı boyutu kayıtlı | `run-log.json` artık her adımın ve koşunun CPU süresini, en yüksek belleğini ve çıktı boyutunu yazıyor (`resources`, `test_f0` ile sınanıyor). 40 zincir koşusunun kaydında: işçi CPU 417–560 ms, işçi en yüksek bellek 36,4–36,7 MB, yürütücü CPU 140–178 ms ve yaklaşık 27 MB, çıktı 5 761 bayt, dış çağrı 0 | `f0-esik-3/4/zincir-aylik-satis/*/*/run-log.json` | Geçti |
| İzlenebilirlik | Her pakette repo, commit, lisans, sürüm, test raporu | 10 pakette lisans (MIT + LICENSE), sürüm, test dosyaları var. Upstream 3 pakette repo ve commit künyede; özgün 7 pakette künye kaynağı standart gereği boş, arşiv fabrika deposunda commit'li (60c7375, 5d907d0, 4e21065, 41a7497). Test raporu: bu ölçüm | `f0-esik-*/beceri.json` (`kart`) | Geçti |

## GitHub'da Linux (`f0-github-linux/`, cgroup v2)

İş akışı `.github/workflows/f0-kurulum.yml`, yalnız bu dala itişte ve yalnız `ubuntu-latest` üzerinde çalışır.
Her koşu sıfırdan bir makinede DEMO.md kurulumunu, kafes tanısını, doktoru, ağsız senaryoları iki kez, 20'lik
zinciri ve regresyonu koşar.

| Koşu | Commit | Kurulum (depo → doktor + 3 senaryo) | doktor | Senaryolar | Zincir | Regresyon |
| --- | --- | --- | --- | --- | --- | --- |
| 48827381350 | `3838707` | 11 s | hepsi TAMAM (cgroup v2) | 3/3, ikinci kez 3/3 | 20/20, tek özet | 190/190, kapı GEÇTİ |
| 48828251310 | `a441e67` | 10 s | hepsi TAMAM (cgroup v2) | 3/3, ikinci kez 3/3 | 20/20, tek özet | 190/190, kapı GEÇTİ |

Önceki ölçümde (`f0-github/`, koşu 48808197851) aynı makinede doktor `cgroup_v1` için SORUN veriyor ve
senaryolar `RUNNER_UNAVAILABLE` ile duruyordu; aradaki fark cgroup v2 desteği ve uv'nin sürüm linkinin
kafese taşınmasıdır.

Bu makinedeki kurulum ölçümünde bir bulgu: uv'nin `/root` altına kendi Python'unu kurduğu bir makinede DEMO.md
adım 2 o Python'u seçer ve doktor `ortam_izinleri: geçilemeyen dizin: /root` der (kafesteki `nobody` oraya
giremez). Ölçüm, uv'nin bu makinede önceden kurulu kendi Python'u gizlenerek, sistemin python3.12'siyle yapıldı;
DEMO.md'nin Hata giderme tablosuna bu satır eklendi.

## macOS ve Windows (sonraya ertelendi)

Ayrı dalda (`platform-macos-windows`, `8192dbf`) iki kafes yazıldı ve GitHub'da denendi, bitmedi:

- Windows (AppContainer + iş nesnesi): yalıtım ölçümlerinin hepsi tuttu; bellek ve işlemci sınırı gerçekten
  uygulandı; zincir kafeste sonuna kadar koştu, toplamlar doğru. Excel dosyası Linux'takinden tek alanda
  farklı: Python'un ZIP yazıcısı Windows'ta "oluşturan işletim sistemi" kodunu 0 yazıyor (Linux'ta 3);
  içerik aynı. Bayt eşitliği için `sales-xlsx-write` yeni sürüm ister.
- macOS (Seatbelt + nobody + çekirdek bellek sınırı): eski bellek sınırı çağrısı macOS 26'da EINVAL veriyor;
  çalışan çağrı bulundu ama o hal GitHub'da denenmedi.
- Standart v3.0.0 paketleri yalnız Linux için tanımlıyor (`runtime.platform`: `linux-x86_64`,
  `linux-aarch64`); macOS ve Windows'ta koşmak standart kararı ister.

Sydm'nin bu iş için kararı (11 Aralık, proje sohbeti): "Kafes olsun"; "bellek ve işlemciyi takip et ag kesmeyi de."
Buna göre macOS ve Windows kafesi:

- beceriyi çalıştırır ve sonucun dönüp dönmediğini denetler;
- bellek ve işlemci kullanımını ölçüp koşu kaydına yazar, sınır koymaz;
- ağı keser.

Linux kafesi olduğu gibi kalır (sınırlar dahil).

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
$PY kalite/f0_esik.py onay --cikti runs/<ad>/onay.json                        # usta kayıtları (§9.2)
$PY kalite/regresyon.py --python $PY --cikti runs/<ad>
```

Pivot için işçi ortamına ek olarak: `uv pip install --python $PY --require-hashes --no-deps -r requirements-pivot.txt`.
