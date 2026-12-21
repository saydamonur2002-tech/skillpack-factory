# Kaynak kaydı: skillpack-eslestirici 1.1.0

- Uygulama türü: `original` (`source: null`).
- Çalışan sembol: `tool/main.py` içindeki `aday_zincirleri_listele`; her çağrıda `main()` tarafından yürütülür.
- Görev tanımı: Arşivdeki etiketlere bakarak istenen çıktı etiketine giden aday Skillpack zincirlerini listeler.
- Doğruluk referansı: [tests/oracle/elle-hesap.md](tests/oracle/elle-hesap.md). Beklenen değerler paket kodu çalıştırılmadan elle yazıldı; hata vektörleri yazılı sözleşmeye dayanır.
- Referans davranışın yeniden üretimi: elle hesap dosyasındaki her başlık bir vektör kimliğidir; `python -B -m pytest tests/test_contract.py` vektörleri gerçek CLI üzerinde çalıştırır.
- Üçüncü taraf bileşen: pakette yok. Test ortamı (scope `environment`): iniconfig 2.3.1, packaging 26.4, pluggy 1.7.0, pytest 8.3.4; çevrimdışı wheel, sürüm ve SHA-256 ile sabit.
- `packaging` için `Apache-2.0 OR BSD-2-Clause` ifadesinden `BSD-2-Clause` dalı seçildi: izin listesinde, atıf dışında ek koşul getirmeyen dal.
- Değişiklik (1.1.0, 1.0.0 üzerine):
  - Varsayılan `kabul` `yayin` yerine `gelistirme` oldu; `gelistirme` artık kendi testleri geçmeyen paketi almaz.
  - Arşive mantık uygulamasının 102 paketi eklendi (toplam 111 satır). Bu paketler ayrı ZIP olmadığı için `manifest.json` özetiyle bağlıdır. Etiket, asal ve küme atamaları taslaktır; karar Onur'undur.
  - Sorguya isteğe bağlı `islev` alanı eklendi.
  - Aynı küme ve işlev etiketine sahip ikinci paket artık yok sayılmıyor; INTERNAL_ERROR verir.
  - Etiketler sıralı özellik listesi oldu; eşleşme bölünebilirlik ile birlikte sıra korumasını da ister.
  - Arama derinlik derinlik yapılıyor: plan sınırı aşılınca boş liste yerine bir önceki derinliğin tam sonucu döner.
  - Yanıt boyutu bekçisi, `tests/test_kurallar.py` kural testleri ve 5 yeni vektör eklendi.
- `assets/` altındaki dosyalar birinci taraf veridir (MIT), SHA-256 ile `files_sha256` içinde bağlıdır.
