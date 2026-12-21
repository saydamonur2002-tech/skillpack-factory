# Kaynak

Özgün Skillpack uygulaması. Çalışan sembol: perform, tool/main.py.
Doğruluk referansı: [beklenen sonuçlar](references/expected-results.md), beceri koşusundan önce elle yazıldı.

Blok (kademeli) tarife genel tanımı: tüketim ardışık bloklara bölünür, her blok kendi birim fiyatıyla ücretlendirilir (ABD Enerji Bilgi İdaresi EIA yayınlarındaki "block rate" yapısı; kamu malı). Tarife değeri alınmamıştır. Beklenen tutarlar beceri koşusundan önce elle, her satır için kademe payları tek tek yazılarak hesaplandı; yalnız aritmetik denetimi için `fractions.Fraction` ile ayrıca çarpıldı ve yuvarlandı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.
