# Arayüz — yeni modele aktarıldı

Usta (23 Aralık 2026): "modele aktar". Başta konan sınır ("arayüze dokunma, arayüzü bu modele aktarma") bu
sözle kalktı. Eski arayüzün dalına (`claude/adoring-babbage-t5q5z7`) **dokunulmadı**; aktarım bu dalda,
`chain/arayuz/` altında yeni dosyalarla yapıldı. Paket, usta onayı, imza üretilmedi.

## Kullanım

`chain/` içinden:

```
python3 arayuz/kopru.py "Bugün günlerden ne?" gun=Çarşamba
python3 -m unittest arayuz.test_arayuz -v        # 8 test
```

```
Bugün günlerden ne?
kök ve ek: Bugün = bilmiyorum (Bugün | bugün); günlerden = gün + ler + den (gün; pl, abl); ne = ne (ek belirsiz)
kararlı kök: bug + gün + ne
bütün: 1 (3 parça)
model: Bugün Çarşamba günüdür
```

## Eski arayüzden korunan

Sözleşme: `yuvalar(mesaj, …)` → tur, `goster(tur)` → `{"baslik", "metin", "satirlar", "tumce", "yuvalar"}`.
Başlık ("Eşleştir"), ileti sınırı (4096 bayt) ve satır sınırı (500) eski `dil-aktarma.json` değerleridir.

Gösterim kuralları (eski `goster` açıklamasından):

- İlk satır iletidir.
- Her yuva bir satırdır: `<yuva adı>: <değer>`.
- Boş kalan yere "bilmiyorum" yazılır.
- Hiçbir yuva bir şey vermediyse iletiden sonra yalnız "bilmiyorum" yazılır ve cevap biter.
- Uzun satır sınırda bölünür, kısaltılmaz. Sınırı aşan ileti kesilmez; tur başlamaz.
- Sabit tümce yoktur; arayüz karar vermez, işi yapmaz, becerilerin sonucunu yazar.

## Değişen: dört yuva

| Eski yuva | Yeni yuva | Beceri |
| --- | --- | --- |
| oyun (Wittgenstein) | kök ve ek | `leibniz-ayir` + seçim ölçüsü (en az ekli; eşitlikte seçim yok) |
| anlam (Weisgerber) | kararlı kök | `kokses-ayir` |
| nesne (Heidegger) | bütün | `rar-butunle` (her parça 1, bağ artı, bütün 1) |
| öznel (Ponty) | model | MLM zinciri: komut → yöntem → çıktı (arşiv ve data ile) |

Eşleme sıradır, anlam eşlemesi değildir: eski yuvanın yaptığı iş yenisinde yoktur. Dört yuva sayısı korundu
(işleyiş metni: "Katmanda 4 beceri").

## Aktarılmayan

| Eski arayüzde | Durum |
| --- | --- |
| Sembolik dil (C) çevirisi, `kod_dil.py`, `kod-bag.json` | Aktarılmadı. Yeni modelde C ayrıştırıcı yok. |
| Bilge, Loki, Erdem satırları; persona; okutma | Aktarılmadı. Bunlar eski yuvaların ve `kod_dil`in çıktısına dayanıyordu. |
| Yürütücü, paket kataloğu, işçi kafesi (S1-S9) | Kullanılmıyor. Yeni becerilerin standart paketi yok; arayüz onları doğrudan çağırıyor. |
| Sunucudaki `POST /dil` yolu | Bağlanmadı. O yol eski arayüzün dalındaki `sunucu.py`'de; bu daldaki sunucuda yok. Arayüz komut satırından ve `kopru.yuvalar` / `kopru.goster` ile çalışır. |
| Hafıza klasörü, öğrenme kaydı, adaptif kural yazıcı | Aktarılmadı. |
| 29 cevap kuralı | Yazılı kurallar alınmadı; yukarıdaki altı gösterim kuralı uygulanıyor. |
| İngilizce dil kümesi | Aktarılmadı (usta: "sadece türkçe"). |

## Bilinmesi gerekenler

- **Model yuvası neredeyse her iletiye "bilmiyorum" der.** MLM arşivinde yalnız örnek gün sorusu öğretilmiş
  durumda (usta onaylı kayıt değil). Eğitim adımları arşive bir şey yazmıyor.
- **Data.** Model yuvası datayı çağırandan alır (`gun=Çarşamba`). Arayüz saati, ağı okumaz.
- **Söz sınırı farkı.** İlk üç yuva sözü noktalamasız görür (`ne`); model yuvası iletiyi olduğu gibi görür (`ne?`),
  çünkü MLM'de söz yazıldığı gibi aranır.
- **Tümce başı büyük harf.** `Bugün` kök ve ek yuvasında "bilmiyorum (Bugün | bugün)" çıkar; kararlı kök yuvasında
  sorun olmaz (`bug`). Bu, EGITIM.md'deki açık kararın aynısıdır.
- **Hız.** İlk ileti ~1 sn (veri yüklemesi), sonrakiler söz başına 0,05-0,5 sn.
