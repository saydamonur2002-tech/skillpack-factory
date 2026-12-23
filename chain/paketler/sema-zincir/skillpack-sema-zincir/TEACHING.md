# Öğretim kaydı: skillpack-sema-zincir

Sürüm: 0.1.0

## Kullanıcının sözleri

- 23 Ara 2026: "Chainweayer=>al sadece o yeteneği al."

## Kurallar

Kural kaynaktan (ChainWeaver, chainweaver/analyzer.py) aynen alındı; yeni kural eklenmedi.

1. B paketi A paketini izleyebilir, eğer B'nin girdi şemasındaki her alan için: alan A'nın çıktısında yoksa alan zorunlu değildir; varsa türü aynıdır. Örnek: kaynak-ornegi, tur-farki, istege-bagli-eksik.
2. Paket kendini izlemez. Bir zincirde aynı paket iki kez geçmez. Örnek: dongu.
3. Zincir uzunluğu azami_derinlik değerini aşmaz (verilmezse 3). Tek paketli zincirler de listelenir. Örnek: derinlik-1.
4. baslangic verilirse yalnız o paketle başlayan, bitis verilirse yalnız o paketle biten zincirler listelenir. Örnek: uc-filtreli.
5. Paket adayı sınamaz, çalıştırmaz, sıralamaz, seçmez. Yalnız listeler.

## Sınırlar

Alan adları farklıysa (örnek: content_text ile csv_text) bağ kurulmaz. Düz değer döndüren paketin (sonucu nesne olmayan) çıktı alanı yoktur.
