"""
# Model İşleyiş Tasarımım

## Sayfa 1: Deterministik Model
Ters görme ⇒ Bağıntı mimarisi → ~~Kelimeleri~~ ilişkilendirme (örüntüleştirme)
Obje 1, Obje 2, Obje 3:
- İlişki parçada → Sayısal ... [?]
- Temel parçada → sabit bağıntı → Kurallandırma → yani mantıksal episteme çıkarımı
(Vektör mimarisi değil) → Klasik denetim [?] "..." [?]
Sıklık yasak X. İstatistiki kullanımın hangi amaçla seçildiği önemli.
TERS-CBOW
X (girdi) ⇒ { Parça 1, 2, ... x } → dağıtık kod → Çıktı [Sonra]
Dağıtık kuralların sentezlenmesi sonucunda oluşan mantıksal çıktı oluşturma.
Kod dili → Linguistik yaklaşımla [?] sentezlenen "C" [?]
(Eşleştirmeli) → Dil ⇒ Kod parçacıklı dönüşüm [?]
Sembolik yapılar = Dilde tanımlar.

## Sayfa 2: TRANSFORMER
~~Encoder~~, ~~Decoder~~
Multi + Data + CODER → Görevi eş zamanlı işleyebilir.
Parça 1, Parça 2, Parça 3, Parça 4 ... ⇒ Model hedefi tanımlar.
"Bugün günlerden ne?" → Data = Bugün X günüdür
Deterministik (gramer) sınırları
Soru ⇒ Gramer. Cevap şekli [?] ⇒ Data aktarılır.
⇒ Görevler çeşitli [?] adımlara bölünür.
⇒ Kural dizilimi tanımlanır [Neden-sonuç].
⇒ Sıralı mantıkla yapılır. (Eşzamanlılık ⇒ Aynı anda)
⇒ Ana işlemde (toparlama) ⇒ Birleştirilir.
(Tek görev ↳ App yap [?])
Vektör → O kuralların dizilimini tanımlar → Parçalar o anda eyleme geçer.

## Sayfa 3: Vektör ⇒ Koordinat
Linguistik vektör ⇒ Deterministik olarak işlevsizdir. Ama [Leibniz mimarisinde] yönergedir [?].
Vektör → Adımları hafızada + dille tanımlar.
Adım 1, Adım 2, Adım 3 ... ⇒ Gerekli data bölünür [?] ⇒ Birleştirilir [Net] [?]
Aynı anda, ama veri sırası yapılır ⇐ Adım 1 = Adım 2 = Adım 3
Sınır ⇒ İşlemcinin hesaplama gücüdür.
Öncelik mekanizması → Öncelik yoktur. Ana görev eşit önemlidir [?]. Data yardımına giren [?] daha önemlidir. Kural kısıtı en az [?] olan statiktir [?].
(Dikkatsiz [?]) Attention is on it? Neyi hesaplamalıydı?
~~Parametre ⇒ X~~
KNK. Dil yerine yapılan işi puanla? ~~→ Anlık olarak hafızada gereken~~
Hesaplanan şey: hata / iş < 98,9
Çıktının doğruluğudur.

## Sayfa 4: Data ve içerik üretimi
Bilmiyorum = Konu hakkında olmayan datada iş yapılmaz.
Data ⇒ Anlık çekilir ⇒ Hafızada kullanılır.
[AI SDK] ⇒ Data = Anlık netten çekilir. Gerekli [?] iş verilir? → Hafıza ← Önemlilik
Eşleştirici ile yapılacak [?] (Linguistik kod yazımı [?]) = Arşivleme
Kişi (kullanıcı) öz tanıtması [?] tutulur.
⇒ Yani içerik üretimi
Girdi: Parça 1 (Data) ... Girdi: Parça α ⇒ Sembolik içerik üretilir (epistem, eylem [?])
⇓ Nedensellik mimarisi ile ya da olağan senaryo kalıpları bulunur.
⇓ Özel Skillpack ile araçlar [?] tasarlanır ⇒ otomatik ... [?]
⇐ Tasarı üzerinde işlem yapılarak üretim yapılır.
Görsel + Metin + Ses

## Sayfa 5: Deterministik LM ve küme dili
... [?]
AI SDK ... [?]
Sağlayıcı gerekli midir? → Değildir (çünkü local).
Kod yazımı? ⇒ Kaç [?] bayt? txt? → Peki 0-1? { Hiç yok değil mi?
LLM = ?
Deterministik LM ⇒ Anlam [?] → Görevi tanımla [?], uygun ADIMLARA göre görev kodlarını yaz.
Küme dili (Linguistik = Mantıksaldır) (Sayı katmanı = Nesneldir [?], matematiksel)
Küme ↓ Geometriktir.
Dil (Language) = Kod sembolüdür. Dil kümesi = Kod arşividir.
⇒ Bilgi kod üretimi? Yoksa koşullanmış iş üretimi midir?

## Sayfa 6: AI-SDK Aplikasyon? Not-JEPA
Karmaşık bir torba, yani bohçadır [?]. Aradığını bulmak için saatler harcarsın.
Sıralı ve yeri belli olan (kelime) linguistik kümede. Vektör? Nasıl seçer?
Komut? → Vektöre iş tanımla?
⇒ İş ⇒ kural tanımı, katmansal olarak (4 adet) kur.
⇒ Arasında adımlar tanımlanır (eşlenir).
(Konum imzası [?] gerekli midir?)
(Nedensel eşleme?) ⇒ Not-JEPA
+ Hafıza → Katmanda 4 beceri = 4 vektör eşlenir. Her parça kendi işini yapar. Anlamı sormaz [?]. Anlamdan bilgiyi alır → uygular [?], eşleştirici = tanımlar. En son sentezleyerek.

## Sayfa 7: Dikkat, o ne?
Bir makine hesaplayıcıdır? Onu neden tek bir matematiksel formülde katlarsın [?]?
O hâlde haritanı sabitleyip hesabı (vektör) serbest bırakırsın.
Tek iş = Vektör = Yönerge [?] [Geri kalan hesap fazlalıktır LLM'de ⇒ Verimsiz]
Dil = Parça = Sembol
Sembol1 + Sembol2 = Anlam1
Sembol2 + Sembol1 = Anlam2
↳ Mantıksal anlam sentezi?
↳ Her parça alınan komuttan anlamını çözer ve sebep ⇒ sonuç ilişkisiyle geri yansıtılır. Yansıtma işlemi [?] ve kullanıcının ihtiyacı olan dönütle ve işin yapılması ile yapılır.
Dikkat
O ne?

## Sayfa 8: TERS-ANLAM
Q ⇒ Ne istiyor? ⇒ 4 vektör-beceri
K ⇒ Ne yapmalıyım? ⇒ Leibniz + Q
V ⇒ Nasıl sıralanacak? ⇒ Q + K = Çıktı
(Geniş [?] matematik? O da benim alanım değil!!!)
Hesaplama ⇒ İşlemci + RAM + Bellek
Kombinasyondur [?]. Abartma, gerektiği kadar hesapla.
⇒ Minimum iş ⇒ Maksimum verim + Metin çıktısı?
⇒ İşi tek başına hiç kimse yapamaz. Uygun alet olmadığı sürece süreç uzar ve enerji israfıdır.
~~Dil (LM)~~
Mantıksal LM + Skillpack ⇒ Hızlı adımlar ve yeterli çıktı

## Sayfa 9: Mantıksal zekâ
Tek bir bakış açısı → x, y, z, t
4 farklı iş (görev) ⇒ 4 farklı tanımlama (sadece o iş içindir)
↳ Eşleştirici → Data + 4 bakışı kural mimarisi ile eşleştirir.
Girdi ⇒ Komuttur. → Anlam ⇒ Çıktıdır.
Karmaşıklık kusurdur. Basitlik işin doğru ve düzgün aktarımıdır.
Bu sebeple LLM sektörü [?] çok saçma bir kusura sahip.
MLM → ~~LLM~~ İş yapma, uygun ARAÇLARI kullanır [?].
ADAMLARIN AMACI yok. Ne istediklerini bilmiyorlar.
Not Süper Zekâ ⇒ MANTIKSAL ZEKÂ
"""
