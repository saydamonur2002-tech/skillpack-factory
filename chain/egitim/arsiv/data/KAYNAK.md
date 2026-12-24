# Data arşivi

Usta (24 Aralık 2026): "Anti-JEPA eğitimi birincil kaynaktan yapılmalı. Ve gündelik durumlar için açık kitaplar
gerekli." / "Masal/efsane/hiakayw/mit/tiyatro/felsefe de/şiir/musiki ...." / "Benim repomda=>geniş data arşivi
yap.=>oradan datayı alabilsin kayıtlarda".

Bu klasör modelin hafızasına bağlı data arşividir. Her dosya bir türün kayıtlarıdır (`<tür>.json`); model datayı
buradan alır (`egitim/kaynakca.py` `yukle`). Arşivi `egitim/birincil.py` kurar.

## Kaynak ve lisans

- Kaynak: Türkçe Vikikaynak (https://tr.wikisource.org), yapıtların kendi metinleri (birincil kaynak).
- Vikikaynak'taki metinler kamu malıdır ya da Creative Commons Atıf-AynıLisanslaPaylaş (CC BY-SA 4.0) ile
  yayımlanır: https://creativecommons.org/licenses/by-sa/4.0/deed.tr . Bu klasördeki kayıtlar o metinlerden
  türetilmiştir ve aynı koşullarla paylaşılır. Her yapıtın başlığı ve adresi kayıt dosyasının `yapitlar` alanında,
  bütün liste `egitim/kaynak/birincil/kaynaklar.json` içindedir (adres, tür, kategori, sha256 özeti, tümce sayısı).
- Bu lisans yalnız bu data klasörü içindir; deponun kodu ve Skillpack paketleri kendi lisanslarındadır.
- Üçüncül sayfalar (konu anlatımı ve ders notu siteleri) bu arşive alınmaz.

## Kayıt biçimi

`{"aciklama", "yapitlar": {no: {"baslik", "adres"}}, "tumceler": [kayıt]}`; kayıt:
`{"kaynak": "birincil", "ders": tür, "kod": "vikikaynak:<yapıt no>.<tümce no>", "kokler", "dizi", "kurulan", "ham",
"soz_sayisi"}`.

- `kurulan`: tümcenin parçalarından (kök + ekler) yeniden kurulmuş hali; kurulamayan tümcede `null`.
- `kokler`, `dizi`: tümcedeki sözlerin kökleri (küme ve sıra); konu eşlemesi bunlarla yapılır.
- Ham sayfa metni depoda durmaz; adresinden yeniden indirilir (`python3 egitim/birincil.py indir`).

## Yeniden kurma

```
python3 egitim/birincil.py liste        # tür kategorilerinden yapıt listesi
python3 egitim/birincil.py indir [n]    # ham metinler (yerelde); istekler arası en az 3 sn
python3 egitim/birincil.py kur          # bu klasördeki kayıt dosyaları
```
