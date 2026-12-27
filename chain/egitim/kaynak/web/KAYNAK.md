# Web kaynakları (felsefe ve mantık)

`kaynaklar.json`: 225 kaynağın adresi, kademesi, dersi, çıkarılan metnin sha256 özeti ve tümce sayısı.
Sayfaların ve dosyaların metni depoya **konmadı**; telifleri sahiplerindedir. Depoda yalnız metinden türetilen kayıt
vardır (`../../arsiv/web-ek.json`: söz -> kararlı kök, kararlı kök dizileri; `../../sonuc/web-ozet.json`: sayılar).

| Site | Erişim kuralı (23 Aralık 2026) | Alınan |
| --- | --- | --- |
| tahtaapp.com | robots.txt: genel erişime açık | 9-11. sınıf felsefe ve mantık konu anlatımları, 14 sayfa |
| rehberpanda.com | robots.txt: Claude botlarına açık olduğunu yazıyor; Crawl-delay 1 | TYT/AYT felsefe ve mantık notları, 36 sayfa |
| acikders.ankara.edu.tr | robots.txt yok; açık ders malzemesi | Felsefe Bölümü 1-4. sınıf dersleri ve İLH110 Mantık, 175 kaynak |
| sinavtime.com | robots.txt: ClaudeBot, anthropic-ai, Claude-Web yasak; `ai-train=no` | **alınmadı** |

İstekler arasında en az 1,5 saniye beklendi. Yeniden toplama: `python3 egitim/web.py` (betiğin başındaki açıklama).
