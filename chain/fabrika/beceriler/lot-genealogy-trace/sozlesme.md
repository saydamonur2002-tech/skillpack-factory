# lot-genealogy-trace 0.1.0 sözleşmesi

Görev: girdi→çıktı lot bağlantılarından verilen bir lotun ileri (türeyen) ve/veya geri (kaynak) bütün lotlarını bulur.

Girdi: `{"table": ortak tablo, "parent_column": ad, "child_column": ad, "lot": metin, "direction": "forward"|"backward"|"both"}`; başka alan yok; iki sütun adı farklıdır.

- Bir satır = `parent` lotu `child` lotunun üretiminde kullanıldı. Lot hücreleri boş olamaz; lot eşitliği birebir dizgi eşitliğidir. Tekrar eden bağlar bir kez sayılır.
- `lot` tabloda (iki sütundan birinde) bulunmalıdır; yoksa girdi geçersizdir.
- `forward`: parent→child yönünde ulaşılan lotlar; `backward`: child→parent yönünde ulaşılan lotlar; `both`: ikisi ayrı ayrı.
- Derinlik: o yönde verilen lottan en kısa bağ sayısı (1'den başlar). Döngüler sonsuz dolaşmaz; verilen lotun kendisi sonuca girmez.
- Çıkış sütunları sabittir: `lot`, `direction` (`forward` ya da `backward`), `depth` (ondalıksız tam sayı metni). Satırlar `direction` sonra `depth` (sayısal artan) sonra `lot` (Unicode kod noktası) sırasıyla. Ulaşılan lot yoksa satırsız sonuç.
- Her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
