# Sektör 9: Elektronik montaj

Tarih: 2026-12-12. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı toplu, en sonda.

## Yeni beceriler (0.1.0, ilk hakem koşusunda PASS, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| pcb-trace-width | 40 | IPC-2221 eğri uydurması; geçerlilik I ≤ 35 A, ΔT 10–100 °C, bakır 17.5–105 µm (yalnız µm), W ≤ 400 mil |
| pcb-impedance | 39 | IPC-2141 / Motorola mikroşerit ve şerit hat formülü; kamu malı kaynak doğrulanmadı |
| resistor-color-code | 40 | 4 ve 5 bantlı renk kodu; değer, tolerans |
| smd-code | 39 | 3 hane, 4 hane, R gösterimi, EIA-96; "47R" EIA-96 okunur (3.01 Ω), 47 Ω için "47R0" |
| voltage-divider | 39 | Vout = Vin·R2/(R1+R2), akım ve güç |

## Zincirler (hepsi GEÇERLİ, completed, xlsx beklenenle ESIT)

009-01 BOM malzeme ihtiyacı, 009-02 gerilim bölücü, 009-03 direnç renk kodu, 009-04 Gerber aperture sayımı, 009-05 PCB empedans,
009-06 Ohm ve güç, 009-07 bileşen envanteri, 009-08 SMD kod, 009-09 PCB iz genişliği, 009-10 test verimi.

Taramadan sapma: 009-01'de grup toplamı adımı düştü (bom-explode yeterli). 009-04 Gerber ayrıştırmaz; önceden çıkarılmış aperture CSV'si sayar. 009-07 çıkarma + bayrak kullanır, min_stok grup anahtarıdır. 009-10'da grup sayımı yerine grup toplamı.

## Bozuk veri durdurma

- 009-08 geçersiz SMD kodu "4r7" (küçük harf) → `coz`.
- 009-09 akım 40 A (aralık dışı) → `genislik`.
- 009-03 ilk bant siyah → `coz`.

Kalite kapısı GECTI: 009-05, 009-09, 009-07.

## Açık noktalar

- smd-code: "47R" ile "47R0" farkı tasarım kararıdır; usta görmeli.
- pcb-impedance: formülün kamu malı ya da uygun lisanslı birincil kaynağı doğrulanmadı; usta karar verecek.
- voltage-divider sözleşmesinde geçersiz bir örneğin açıklaması yanlış: Vout 33 haneye çıkar diyor, oysa yalnız akım taşar. Örnek yine geçersiz; düzeltilmedi, kayda geçti.
- pcb-trace-width yalnız µm bakır alır (oz yok).
- Kaynaklar ağsız ortamda bellekten yazıldı.
