# gs1-check-digit 0.1.0 sözleşmesi

Görev: GS1 anahtarlarının (GTIN-8, GTIN-12, GTIN-13, GTIN-14, SSCC-18) mod-10 kontrol hanesini hesaplar ya da doğrular; sonucu tek yeni sütun olarak en sona ekler. Kaynak: GS1 Genel Şartnamesi, kontrol hanesi hesabı. Diğer sütunlar ve satır sırası değişmez.

Girdi: `{"table": ortak tablo, "code_column": ad, "mode": "compute"|"verify", "output_column": ad}`; başka alan yok.

- Hücre yalnız ASCII rakamlarıdır (`^[0-9]+$`); boşluk, tire, parantez ya da uygulama tanımlayıcısı (`(00)`) yoktur. Hücre sayı değil metindir: baştaki sıfırlar korunur ve sayılır; ondalık metin deseni (`^-?[0-9]{1,32}(\.[0-9]{1,8})?$`) uygulanmaz.
- `compute`: hücre kontrol hanesiz veridir, uzunluk 7, 11, 12, 13 ya da 17. Çıkış hücresi: veri + hesaplanan hane.
- `verify`: hücre kontrol haneli tam anahtardır, uzunluk 8, 12, 13, 14 ya da 18. Çıkış hücresi: son hane hesaplanan haneye eşitse `valid`, değilse `invalid`.
- Hesap: veri hanelerinin (kontrol hanesi hariç) en sağdakinden sola doğru ağırlıklar 3, 1, 3, 1, …; toplam = Σ hane × ağırlık; kontrol hanesi = (10 − toplam mod 10) mod 10. Örnek: `400638133393` → toplam 89 → hane `1` (`4006381333931`).
- Desene ya da kipin uzunluklarına uymayan hücre bütün girdiyi geçersiz yapar; `verify`da yalnız kontrol hanesi uyuşmazlığı `invalid` sonucunu verir.
- `mode` satır olmasa da doğrulanır. Satırsız tablo: yalnız sütun adı eklenir.
- Her satır başlık genişliğindedir; `code_column` tabloda vardır; `output_column` tabloda yoktur.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
