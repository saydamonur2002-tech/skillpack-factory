# bom-explode 0.1.0 sözleşmesi

Görev: tek seviyeli ürün ağacı (BOM) bağlarından verilen bir ürünü bütün alt seviyelerine patlatır ve her bileşenin toplam ihtiyaç miktarını hesaplar.

Girdi: `{"table": ortak tablo, "parent_column": ad, "child_column": ad, "quantity_column": ad, "item": metin, "quantity": ondalık metin}`; başka alan yok; üç sütun adı birbirinden farklıdır.

- Bir satır = bir birim `parent` için `quantity_column` kadar `child` kullanılır. Ürün hücreleri boş olamaz; eşitlik birebir dizgi eşitliğidir. Bağ miktarı > 0. Aynı (parent, child) çifti birden çok satırda geçerse miktarları toplanır.
- `item` tabloda `parent` olarak bulunmalıdır; `quantity` > 0. İkisi satır olmasa da doğrulanır; satırsız tabloda `item` bulunamayacağından girdi geçersizdir.
- Tabloda herhangi bir döngü (kendine bağ dahil, `item`'dan ulaşılmayan kısımda olsa da) varsa girdi geçersizdir.
- Toplam miktar: `item`'dan bileşene giden her yol için yol boyunca bağ miktarlarının çarpımı × `quantity`; farklı yollardan gelen miktarlar toplanır. Ara montajlar da listelenir; `item` listelenmez.
- Seviye: `item`'dan bileşene en uzun yolun bağ sayısı (alt seviye kodu; doğrudan bileşen 1).
- Çıkış sütunları sabittir: `component`, `level` (ondalıksız tam sayı), `total_quantity`. Her ulaşılan bileşen bir kez; satırlar `level` sayısal artan, eşitlikte `component` Unicode kod noktası sırasıyla.
- `total_quantity` kesin hesaplanır; 8'den çok kesir basamağı gerekirse en sonda bir kez 8 basamağa `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır; sonra en kısa biçimde yazılır (sondaki kesir sıfırları ve boş kalan nokta atılır: `2.50`→`2.5`, `6.0`→`6`; yuvarlanınca 0 kalırsa `0`). 32 tam basamağı aşarsa girdi geçersizdir.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz).
- Her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır. Çıkış yeni tablodur: üç sabit ad birbirinden farklıdır ve girdi tablosunda aynı adlı sütun bulunması sorun değildir.
- Kurala uymayan tek bir hücre (yalnız `item`'dan ulaşılmayan satırlarda olsa da) bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
