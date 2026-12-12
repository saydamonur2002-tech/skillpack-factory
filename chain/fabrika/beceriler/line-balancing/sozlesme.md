# line-balancing 0.1.0 sözleşmesi

Görev: görev süreleri, öncelik ilişkileri ve takt süresinden görevleri istasyonlara en büyük aday kuralıyla (Largest Candidate Rule; Groover, Automation, Production Systems and CIM) atar.

Girdi: `{"table": ortak tablo, "task_column": ad, "time_column": ad, "predecessors_column": ad, "takt": ondalık metin}`; başka alan yok; üç sütun adı birbirinden farklıdır.

- Bir satır = bir görev. Görev adları boş değil ve birbirinden farklıdır (birebir dizgi eşitliği). Süre > 0. `takt` > 0 ve satır olmasa da doğrulanır.
- Öncül hücresi boş (`""`) ise öncül yoktur; değilse `;` ile ayrılmış görev adlarıdır (kırpma yok). Boş parça, tabloda olmayan ad ya da görevin kendisi geçersizdir; aynı ad iki kez yazılmışsa bir kez sayılır.
- Öncül grafiğinde döngü varsa girdi geçersizdir. Süresi `takt`'tan büyük görev varsa girdi geçersizdir (süre = takt kabul edilir).
- Aday listesi: görevler süreye göre azalan, eşit sürelerde tablo sırasıyla (kararlı) dizilir. İstasyon 1 açılır. Liste baştan taranır; atanmamış, bütün öncülleri atanmış (önceki istasyonlarda ya da bu istasyonda) ve süresi istasyonun kalan süresine (takt − yük) sığan (≤) ilk görev bu istasyona atanır ve tarama yeniden baştan başlar. Hiçbir görev sığmazsa yeni istasyon açılır. Bütün görevler atanınca biter.
- Çıkış sütunları: `task_column`, `station` (1'den başlayan ondalıksız tam sayı), `station_load` (istasyonun toplam görev süresi), `station_idle` (takt − yük). Satırlar atanma sırasıyla; aynı istasyonun satırlarında yük ve boşta süre aynıdır.
- Süreler kesindir, en kısa biçimde yazılır (sondaki kesir sıfırları ve boş kalan nokta atılır: `4.50`→`4.5`, `6.0`→`6`); negatif sıfır yazılmaz (`station_idle` 0 ise `0`).
- Satırsız tablo: dört sütunlu satırsız sonuç.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz).
- Her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır. Çıkış yeni tablodur: sabit adların girdi tablosunda bulunması sorun değildir, ama `task_column` sabit adlardan biriyse girdi geçersizdir (çıkış sütunları birbirinden farklıdır).
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
