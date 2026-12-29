# ANTİ-JEPA — otomasyon eğitimi (veri bağlantısı kapalı)

Ayrı, isteğe bağlı giriş; eski Skillpack standardı, Factory Task, kontrol,
koordinatörler, Runner, mevcut otomasyon planları ve V1/V2/V3 hattı korunur.
6.2.1-b paketindeki ANTİ-JEPA yaklaşımının (doğrulanmış yöntem saklama,
karşı örnekte reddetme, giriş/çıkış saklamama) otomasyon uyarlamasıdır.
6.2.1-b matematik motoru, eşleştiricisi, kaynak kodu veya özel verileri
buraya aktarılmadı. Matematiksel JEPA terslemesi değildir.
Yöntem değişmemiştir: önce tanımlı Skillpack aracı ve çalışma yolu, sonra
mevcut arşivdeki sentetik kabul örneği, sonra bağımsız çıktı sınaması.
Leibniz/dil katmanı yok; veri yalnız yerel kabul arşivi; olası yöntemler
üretilmez, önceden verilmiş yöntem sınanır.

    Onaylı görev + mevcut kabul örnekleri
                 |
         ANTİ-JEPA eğitim
                 |
      V1 5.15 -> V2 8.17 -> Factory Task -> V3
                 |
      Bağımsız kabul çıktısı denetimi
          /                  \
      doğru                 yanlış / bilinmiyor
        |                          |
    doğrulanmış otomasyon        ret
    tarifini hafızaya al

- Anlık dış veri, F9 veya AI SDK bağlantısı yok. Kullanıcı canlı veriyi erteledi.
- Eğitimde sadece mevcut, önceden yazılmış kabul girdileri/çıktıları kullanılır.
- Görev kimliği, adım bağları, plan SHA-256 ve yöntem SHA-256 saklanır.
  Girdi, iş sonucu veya başarı puanı yöntem hafızasına yazılmaz.
- Bağımsız doğrulayıcı, hedef beceriden önce hazırlanmış beklenen çıktıyı
  kullanır. Bilinmeyen örnek puanlanmaz; doğrulanmamış yöntem üretilmez.
- Bir karşı örnek yöntemi iptal eder, süreç içindeki önbelleği siler;
  yeni aday icat edilmez. Aynı süreçte geçersiz yöntem tekrar kullanılmaz.
- Puan sadece raporlanır: 100 * doğru/doğrulanmış; hata oranı ve doğrulama
  kapsamı ayrıca tutulur. Puan yönlendirme veya öncelik mekanizması değildir.
- Hafızanın yöntem kimliği ve doğrulama durumu süreç içinde tutulur.
  Kalıcı çıktı, doğrulanmış otomasyon tanıtıcılarının manifestidir; ayrı
  bir üretim onayı veya yeni bir plan üretimi değildir.
- Kabul kataloğundaki her görev için tek geçerli örnek vardır. Bu,
  evrensel doğruluk veya görülmemiş veri üzerinde genelleme kanıtı değildir.

## Kullanım

Üretim koşusunda önce mevcut README'deki katalog/Runner doğrulaması yapılır.
`--fixtures` yalnız önceden inceleyip özeti sabitlenmiş kabul dosyasını alır.

    node anti-jepa-cli.mjs --stream --fixtures <reviewed-corpus.json> <sha256>

Her JSON satırı: `{"workflow_id":"9.1"}`. Çıkışta doğrulanmış
`automation` (tarif, plan ve yöntem özetleri) ve ayrı `quality` raporu
vardır; eğitimdeki iş çıktısı dönmez.

## Ölçüm

`test/benchmark-memory.mjs vector`: eski üç-vektör otomasyon yolu.
`test/benchmark-memory.mjs anti`: aynı 221 kabul örneğiyle ANTİ-JEPA eğitimi.
`SKILLPACK_TEST_PLANS` ve orijinal paket CLI'larına ait test ortamı gerekir.
Her ikisi yerel gerçek paketlerle ve aynı kabul oraklıyla karşılaştırılır;
test köprüsü canlı üretim kafesinin yerine geçmez.
