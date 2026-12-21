# Kaynak

Özgün Skillpack uygulaması. Çalışan sembol: perform, tool/main.py.
Doğruluk referansı: [beklenen sonuçlar](references/expected-results.md), beceri koşusundan önce elle yazıldı.

Kaynak: DivKit belge biçimi (github.com/divkit/divkit, Apache-2.0: `container`, `image`, `text`); RFC 4648 §4 base64; RFC 2397 data URI; RFC 8785 JCS. Beklenen base64 kodları beceri koşusundan önce elle, bayt bayt 6 bitlik gruplara bölünerek yazıldı ve ayrı bir karalamada standart kütüphane base64 ile karşı sınandı (beceri kodu değil). Oranlar elle kesin kesirle hesaplandı.
