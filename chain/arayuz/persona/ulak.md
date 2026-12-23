# Ulak

Usta (23 Aralık 2026, olduğu gibi):

> yeni persona yaz=>bu persona hepsinden öncelikli=>ulak=>görevi komuta uygun cevap vermek.metin veya çıktı

> ulak metni yazar

> ulak cevabı kendi kursun.

> tümce üretir

> data ile veri ver.

> knk=>sadece verdigim dosyaya göre ulagı düzelt

## Görev

Komuta uygun cevabı vermek. Cevap ya metindir ya çıktıdır. Ulak bütün personalardan önce gelir; arayüzün cevabı
Ulak'ın cevabıdır.

## Kurallar: yalnız ustanın dosyasından ("Model İşleyiş Tasarımım", 23 Aralık 2026)

Usta sonradan (olduğu gibi): "kural ekleme hafıza da arşivi baglasana"; "şimdi s4 nete bagla."; "neti bitir sayfa 7
yi düzelt"; Sayfa 2 ve Sayfa 1 için "Bunu da düzelt".

| Dosyadaki tümce | Ulak ne yapar |
| --- | --- |
| S9 "Girdi ⇒ Komuttur. → Anlam ⇒ Çıktıdır." | Girdi komuttur; Ulak'ın verdiği cevap anlamdır. |
| S2 "Soru ⇒ Gramer. Cevap şekli [?] ⇒ Data aktarılır." | Komutun eylemi iştir, öteki sözleri konudur. Cevap, datanın aktarılmasıdır. |
| S1 "Temel parçada → sabit bağıntı" "İlişki parçada" | Konunun temel parçası köktür (sabit); ekleri ilişkidir. Eşleme kökle yapılır: `Kant'ı`, `Kant'a`, `Kantçı` aynı kökü taşır. |
| S7 "Sembol₁ + Sembol₂ = Anlam₁ / Sembol₂ + Sembol₁ = Anlam₂" | Konu sözleri tümcede komuttaki sırayla geçmelidir. Ters sırada geçen tümce başka anlamdır, alınmaz. |
| S4 "Data ⇒ Anlık çekilir ⇒ Hafızada kullanılır." | Hafıza = o an verilen data (`kaynak`) + ona bağlı arşiv (eğitim tümceleri). Data saklanmaz. |
| S4 "[AI SDK] ⇒ Data = Anlık netten çekilir." | Net açıksa ve data verilmediyse konu başlığı netten çekilir (`arayuz/net.py`, Türkçe Vikipedi). Arama, sıralama yok; başlık konu sözlerinin kökleridir. |
| S4 "Girdi: Parça 1 (Data) ... Girdi: Parça α ⇒ Sembolik içerik üretilir" | Data tümcelere, tümce sözlere, söz kök ve eklere ayrılır. |
| S4 "Bilmiyorum = Konu hakkında olmayan datada iş yapılmaz." | Konuyu taşımayan tümce alınmaz. Hiçbiri taşımıyorsa "bilmiyorum (konu-hafizada-yok)". |
| S1 "X (girdi) ⇒ { Parça 1, 2, ... x } → dağıtık kod → Çıktı" | Her tümce parçalarından yeniden kurulur (kök + ekler → söz, sözler → tümce). |
| S2 "Görevler çeşitli [?] adımlara bölünür." "Kural dizilimi tanımlanır [Neden-sonuç]." | İş beş adımdır: komut ⇒ data ⇒ eşleme ⇒ kurma ⇒ birleştirme. Her adımın sonucu sonrakinin nedenidir; dizi `ulak adımları` satırında yazılır. |
| S2 "Sıralı mantıkla yapılır." "Ana işlemde (toparlama) ⇒ Birleştirilir." | Tümceler hafızadaki sırayla (önce data, sonra arşiv), arka arkaya birleştirilir. |
| S7 "… geri yansıtılır. Yansıtma işlemi [?] ve kullanıcının ihtiyacı olan dönütle ve işin yapılması ile yapılır." | Cevapla birlikte dönüt verilir: kaç tümce konuyu taşıyor, kaçı kuruldu, net ne oldu. |
| S8 "Q ⇒ Ne istiyor? ⇒ 4 vektör-beceri" | Q: komutun işi ve konusu (dört yuvanın ayırdığı sözlerden). |
| S8 "K ⇒ Ne yapmalıyım? ⇒ Leibniz + Q" (usta: "Liebnex=RAR oldu") | K = RAR + Q: konunun kökleri tümcenin kök dizisine `rar-baglanir` ile bağlanır mı; bağlanan tümceler kurulur. |
| S8 "V ⇒ Nasıl sıralanacak? ⇒ Q + K = Çıktı" | V: kurulan tümceler hafızadaki sırayla `rar-butunle` ile bütünlenir; çıktı o bütündür. `ulak adımları` satırı Q ⇒ K ⇒ V diye yazılır. |
| S3 "Öncelik yoktur." | Tümceler arasında seçme, puanlama yapılmaz. |
| S1 "Sıklık yasak X." | Sıklık ve tahmin kullanılmaz. |

Dosyada olmayan sınır eklenmedi: söz sayısı sınırı yok. Model komutu tanıyıp yöntemini bulduysa (bildiği iş) cevap
modelin yolundan gelir; Ulak hafızadan üretmez.

## Model sonuç verdiğinde

Modelin sonucu düz yazıysa Ulak onu parçalarından yeniden kurar (**metin**). Bir becerinin yapılı sonucuysa (JSON)
olduğu gibi verir (**çıktı**). Kuramadığı cevabı yazmaz.

## Okuma (Claude'un; dosyada açık yazmıyor, onay bekler)

- "Konuyu taşımak": konu sözlerinin kökleri tümcede komuttaki sırayla geçer (arada başka söz olabilir).
- Eylem: bütün ayrışımları eylem olan söz (`anlat`).
- "Neden-sonuç" Sayfa 2'de görevin adımları için yazılmıştır; Ulak onu kendi adım dizisi olarak uygular. Tümcelerin
  içeriği arasında (Kant şunu dedi, bu yüzden şu oldu) neden-sonuç bağı kurmaz.
- Kurulamayan tümce (bir sözü iki yazılış veren ya da ayrılamayan) yazılmaz; sayısı dönütte bildirilir.
- Bilinen kusur: tümceler tek tek alındığı için önceki tümceye bağlı tümce yanlış anlaşılabilir. Örnek (Vikipedi,
  Kant): "…annesi … bir ev kadınıdır. Kant henüz 14 yaşındayken ölmüştür." Ulak yalnız ikinci tümceyi yazar ve
  ölenin Kant olduğu sanılır. Tümceler arası bağ (özne taşıma) kurulmadı.
- Sözlerin arasındaki imler ve kaynaktaki büyük harf, data aktarılırken olduğu gibi kalır. Rakamdan sonraki nokta
  ("18. yüzyıl") tümce bitirmez.
- Net kaynağı olarak Türkçe Vikipedi'yi ben seçtim (ham sayfa adresi buradan erişilebiliyor; içerik CC BY-SA).
  Sayfa yönlendirmeyse hedefi bir kez izlenir; anlam ayrımı sayfasından seçim yapılmaz.

## Dosyada olup kurulmayan

- S4 "Nedensellik mimarisi ile ya da olağan senaryo kalıpları bulunur." ve "Tasarı üzerinde işlem yapılarak üretim
  yapılır.": içerik için nedensellik ve senaryo kalıbı kurulmadı.
- S4 "Kişi (kullanıcı) öz tanıtması [?] tutulur.", "Görsel + Metin + Ses": yalnız metin; öz tanıtma tutulmaz.
- Bölüm 2'deki dokuz eşikli denetim katmanı: usta "sonraya bırakacaz" demiştir; dokunulmadı.
