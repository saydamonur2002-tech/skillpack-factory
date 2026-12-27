# Otomasyon fabrikası — ikinci hat (pilot)

Bu katman mevcut SP03 atomik beceri fabrikasını, Skillpack 3.0.0 standardını,
`skillchain-plan/0.1` şemasını, Runner'ı veya Hakem'i değiştirmez.
İşlev paketleri yeni baştan yazılmaz; kod yürütmeyen zincir planları üretilir.
Linear P-PAT-6 projesindeki 9 koordinatör (PAT-252–PAT-260) ve 17 kategori,
241 tekil görev numarasına eşlenmiştir. Görev numaraları mevcut SP03 kataloğuyla
birebir karşılaştırılır. Bu numaralar RAR için sabit görev tanıtıcısı olarak
kullanılabilir; yeni geometrik RAR koordinatı tanımlanmaz.

## Akış

1. Linear'dan okunan kimlik indeksi (`linear-index.json`).
2. Mevcut `sp03-katalog.json`: göreve izin verilen atomik işlemler.
3. Açık reçete: hangi işlem, hangi sırada, hangi girdi/çıktı bağlantısıyla;
   kesin sürüm ve arşiv SHA-256.
4. Var olan `Catalog` ve `validate_plan`: arşiv, şema ve bağlantı doğrulaması.
5. Deterministik plan ve rapor. Yürütme ayrı olarak mevcut Skillchain/Runner'da.

Linear anlık görüntüsü kaynak bağlantılarının kimliklerinden çıkarılmıştır;
özel doküman metinleri, kullanıcı adları, Linear UUID'leri ve kimlik bilgileri
alana alınmaz. Canlı API senkronizasyonu bu pilotun parçası değildir.
Yenilenen dış indeks `--linear-index` ile verilebilir; biçim ve kapsam uyuşmazsa
üretim durur.

## Çalıştırma (chain/ içinde, mevcut kilitli runtime ortamı ile)

    python -m fabrika.otomasyon.uret --output /tmp/otomasyon-yeni
    python -m skillchain.validate /tmp/otomasyon-yeni/sp03-1-10.plan.json
    python -m unittest fabrika.otomasyon.test_uret -v
    python -m fabrika.otomasyon.test_uret --real-runner

Çıktı dizini mevcut olmamalıdır. Aynı girdilerle iki ayrı dizinde aynı baytlar
üretilir. `--strict` tamamlanmamış reçeteleri de hata çıkışına çevirir.
`report.json` görevlerin koordinatörlerini, işlem izin listesini ve durumunu
içerir; koordinatör, görev kimliğinden ilgili satırı seçebilir.
Üretici işçi çalıştırmaz, ortam işlemlerini işlev gibi paketlemez.
Reçete yoksa `recipe_required`, geçersiz reçete/eksik arşiv varsa `blocked`,
mevcut plan doğrulayıcısı geçerse `plan_validated` üretir.
Bu son durum teknik/üretim yayını veya SP09 onayı değildir.

## İlk iki reçete

- 1.10: tablo filtreleme → tablo sıralama; iki bağımsız atomik işlev.
- 1.11: tablo gruplama/toplama; tek atomik işlev örneği.

SP03 işlem listesi çalışma sırası değildir (bazı işlemler alternatiftir).
Bu nedenle kalan 239 göreve tahmini zincir ya da boş başarı planı yazılmaz.
Her yeni görev için, alanın anlamı ve birimleri doğrulanarak açık bağlamalar
ve kabul örnekleri eklenmelidir. Ortam işlemleri mevcut yetkili servis/ortam
katmanında tasarlanmalı ve ayrıca doğrulanmalıdır; bu hat onları çalıştırmaz.
Reçete sürümü anlam veya bağlama değiştiğinde artırılmalıdır.
Planların yayınından önce §10 uyarınca tam koşu ve hata sonrası durma testi,
kullanılan paketlerin kendi standart kabul ve yayın kanıtları gereklidir.

## Bu dalın test sonucu

Ana kaynak commit 7c2cdf9eea59ea29df696a267c5b9c3b939026f1.
Gerçek üç katalog ZIP'i ve mevcut plan doğrulayıcısıyla yerel 12 test geçti.
İki üretim bayt bayt eşit; 241 görev eşleşti, 2 plan doğrulandı,
239 reçete bekliyor. Hakem kayıtlarındaki pilot paketlerin ayrı ayrı PASS
olduğu görüldü; bu zincire yeni Hakem/yayın onayı verilmedi.
Gerçek Runner deneyi `cgroup-yok` → `RUNNER_UNAVAILABLE` nedeniyle
engellendi; kafes atlanmadı. Hata sonrası durma bir test çifti ile doğrulandı,
gerçek işçiyle henüz kabul edilmiş sayılmaz. Tam regresyon bu ortamda
çalıştırılmadı. Test komutu uygun yalıtımlı Linux ortamı için bırakılmıştır.
Mevcut `skillchain.validate` CLI'sinin dosya okuma deneyi de bu yerel
ortamda kilitli `rfc8785` bağımlılığı bulunmadığından tamamlanamadı;
12 test, aynı doğrulayıcının `validate_plan` girişini doğrudan kullandı.
