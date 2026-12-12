# edifact-delfor-parse 0.1.0 sözleşmesi

Görev: tek bir UN/EDIFACT DELFOR (teslimat çağrısı) mesajını sevk yeri–parça–tarih–miktar tablosuna çevirir. Kaynak: ISO 9735 (UN/EDIFACT sözdizimi) ve UN/EDIFACT DELFOR mesaj yapısı; yalnız aşağıdaki alt küme desteklenir.

Girdi: `{"message": metin}` (ham mesaj metni); başka alan yok. Çıkış: `{"table": ortak tablo}`.

- Ayraçlar: metin `UNA` ile başlıyorsa sonraki 6 karakter sırasıyla bileşen ayracı, öğe ayracı, ondalık işareti, serbest bırakma karakteri, ayrılmış (yok sayılır), segment sonlandırıcıdır; bileşen, öğe, serbest bırakma ve sonlandırıcı birbirinden farklı, ondalık işareti `.` ya da `,` olmalı ve bu dördünden farklı olmalıdır. UNA yoksa varsayılanlar `:` `+` `.` `?` ` ` `'`. Başka yerde geçen UNA geçersizdir.
- Serbest bırakma karakteri, ardından gelen bileşen ayracı, öğe ayracı, serbest bırakma ya da sonlandırıcıyı düz veri yapar (`?+`, `?:`, `??`, `?'`); başka karakterden önce ya da metin sonunda gelirse girdi geçersizdir.
- Her segment sonlandırıcıyla biter; UNA'dan ve her sonlandırıcıdan hemen sonraki `\r` ve `\n` karakterleri atlanır. Metin bir sonlandırıcıyla (ardından yalnız `\r`/`\n`) bitmelidir; boş segment geçersizdir. Segment etiketi `^[A-Z]{3}$` olmalıdır.
- Öğeler etiketten sonra 1'den, bileşenler 1'den numaralanır. Tam olarak bir `UNH` bulunmalı, öğe 2 bileşen 1 `DELFOR` olmalıdır. Yalnız UNH'den sonraki, ilk UNT'ye kadarki segmentler okunur (UNT zorunlu değil). Aşağıda sayılmayan segmentler (UNB, BGM, SCC, PIA, UNZ vb.) ve niteleyiciler sözdizimi denetiminden sonra yok sayılır.
- `NAD`, öğe 1 `ST` ise: öğe 2 bileşen 1 bir sonraki NAD+ST'ye kadar geçerli sevk yeridir; yoksa sevk yeri `""`. Diğer NAD niteleyicileri yok sayılır.
- `LIN`: öğe 3 bileşen 1 geçerli parça numarasıdır; boş ya da eksikse girdi geçersizdir.
- `QTY`, öğe 1 bileşen 1 `113` (teslim edilecek miktar) ise: bileşen 2 miktardır, desen `^[0-9]{1,32}(D[0-9]{1,8})?$` (D = geçerli ondalık işareti; işaret yok, eksi yok). Diğer QTY niteleyicileri (1, 3, 48 vb.) yok sayılır.
- `DTM`, öğe 1 bileşen 1 `2` (istenen teslim tarihi) ise: bileşen 2 tarih, bileşen 3 biçim kodu; yalnız `102` (CCYYMMDD) kabul edilir, tarih takvimde var olan gün olmalıdır (proleptik Gregoryen, `00010101`–`99991231`). Diğer DTM niteleyicileri yok sayılır.
- Eşleme: her QTY+113 bir LIN'den sonra gelmeli ve bir sonraki QTY, LIN, NAD ya da okumanın sonundan önce tam olarak bir DTM+2 ile izlenmelidir; aksi halde girdi geçersizdir. Açık QTY+113 yokken gelen DTM+2 yok sayılır.
- Çıkış sütunları: `ship_to`, `part`, `delivery_date` (`YYYY-MM-DD`), `quantity`. Her QTY+113–DTM+2 çifti bir satır, mesajdaki sırayla; aynı parça–tarih birleştirilmez. Miktar yazıldığı basamaklarla, ondalık işareti `.` yapılarak yazılır (`100,50`→`100.50`); ondalık metin desenine (`^-?[0-9]{1,32}(\.[0-9]{1,8})?$`) uyar, `-0` olmaz.
- Eşleşen çift yoksa dört sütunlu satırsız tablo.
- Kurala uymayan tek bir segment, öğe ya da değer bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
