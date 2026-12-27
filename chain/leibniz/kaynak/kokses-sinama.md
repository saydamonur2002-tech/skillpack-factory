# Kökses Teorisi sınaması

Usta (23 Aralık 2026): "Hepsine uygula bakam teorisi doru mu?"

`python3 leibniz/sina_kokses.py` (`chain/` içinden). Kural kaynak sözlükteki bütün köklere uygulandı: 59.886 kök,
sözlüğün kendi sınıfına göre dört küme. Hiçbir köke elle köken atanmadı.

## Ölçüm

| Küme | Kök | Yapıya uyan | Tek hece | Ünlü uyumu | Dar ünlü akışı | r ile başlayan | n ile başlayan |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Eylem | 1.353 | %99 | %15 | %92 (1037/1116) | %96 (507/526) | 7 | 10 |
| Ad | 16.264 | %94 | %3 | %54 (8310/15361) | %64 (3770/5802) | 375 | 286 |
| Sıfat | 2.792 | %95 | %3 | %58 (1551/2666) | %67 (805/1201) | 39 | 56 |
| Özel ad | 39.477 | %95 | %0 | %55 (21553/38627) | %69 (10926/15789) | 586 | 805 |

- **Yapıya uyan:** kök (ünsüz +) ünlü + ünsüz ile başlıyor, yani kararlı kök çıkarılabiliyor.
- **Tek hece:** kökün tamamı kararlı kök.
- **Ünlü uyumu:** çok ünlülü kökte bütün ünlüler köksesin ünlüsüyle aynı sıradan (kalın / ince).
- **Dar ünlü akışı:** ikinci ünlü darsa köksesin ünlüsünden akıyor (a→ı, e→i, o→u, ö→ü).

## İddia iddia sonuç

| Kitabın sözü | Sonuç |
| --- | --- |
| "Kararlı kökler … tek hecedir"; her söze "kararlı kökler üzerinden geçilir" (s. 111, 31) | **Ayırt etmiyor.** Köklerin %94-99'u bu yapıyla başlıyor; yabancı özel adlar da (%95). Hemen her söze uyan bir yapı, kuramın doğruluğunu göstermez. |
| "eklerdeki ünlü sesler köksesin okunuşuna uyarlar" (s. 106) | **Eylem köklerinde tutuyor (%92), adlarda tutmuyor (%54; iki ünlü için rastlantı payı %50).** Uymayan kökte ek, köksese değil son ünlüye uyuyor: `kitap` → `kitaplar` (kökses `it` ince, ek kalın). Tümce yazıldığı biçimiyle yanlış; doğrusu "ek son ünlüye uyar". |
| "Uyumlu sesler köksesin sesinin uyumlu uzantılarıdır … O'dan u'ya, a'dan ı'ya, e'den i'ye, ö'den ü'ye doğru akarlar" (s. 113) | **Eylem köklerinde tutuyor (%96), adlarda zayıf (%64).** |
| "r' değinge olarak bulunmaz, istisnası yoktur" (s. 29) | **Sözlüğün tamamı için yanlış** (r ile başlayan 1.007 kök). Eylemlerde 7 kök var ve hepsi bir ad + `et` / `la` / `gel` birleşiği: `raptet`, `reddet`, `resmet`, `rehnet`, `reddeyle`, `rastla`, `rastgel`. |
| n' "değinge olarak çok az yerde bulunur ve neredeyse hepsi soru oluşturur" (s. 30) | **Eylemlerde az (10 kök)**; üçü `ne` sorusundan (`nicele`, `nitele`, `nitelen`), yedisi ad + `et` / `ol` / `len` (`naklet`, `neşret`, `niyetlen` …). Adlarda 286 kök. |
| Aynı kararlı kökten çıkanlar "tutarlı" bir bütündür (s. 33); değinge ve kökses anlam taşır (s. 26-30) | **Ölçülemedi.** Veride anlam yok. Görülen: `kap` kümesinde `kap`, `kapa`, `kapan`, `kapat`, `kapak` yanında `kapasite`, `kapital`, `kapari` de var; `kar` kümesinde `kar`, `kara`, `karar`, `karış`, `kartal` bir arada. Kural mekanik uygulanınca ilgisiz sözleri aynı köke bağlıyor. |
| "Türkçede seslilerin uzunlukları eşittir" (s. 9-11) | **Sınanamaz**: yazıdan ses uzunluğu ölçülmez. (Sözlükte düzeltme imli kayıtlar var: `plân`, `duâ`.) |

## Ne anlama geliyor

1. **Tutan bölüm kuramın özgün bölümü değil.** Eylem köklerinde tutan üç şey (ünlü uyumu, dar ünlü akışı, sözün r
   ile başlamaması) Türkçenin bilinen ses özellikleri; kuram bunları kendi sözleriyle yeniden söylüyor.
2. **Özgün bölüm sınanamıyor.** Kökses ve değingenin anlam taşıdığı, kararlı kökün anlamca tutarlı bir bütün
   olduğu iddiası için ölçü yok; kitap da hangi sözün kararlı kök taşıdığını söyleyen bir ölçüt vermiyor
   ("Türkçe" olanlar der, listesi yoktur). Ölçütü olmayan iddia yanlışlanamaz.
3. **Mekanik uygulanınca fazla birleştiriyor.** "Hepsine uygula" kararıyla 59.886 kök birkaç bin kararlı köke
   iniyor ve aynı kümeye ilgisiz sözler giriyor.
4. **Eylem / ad farkı bir ipucu.** İddialar eylem köklerinde %92-96, adlarda %54-64 tutuyor. Eylem kümesinin
   neredeyse tamamının Türkçe kökenli, ad kümesinin alıntı ve birleşik sözle dolu olduğu benim bilgimdir; veride
   köken alanı yok, bu yüzden "kuram Türkçe kökenli sözlerde tutuyor" tümcesini ölçümle değil bu bilgiyle
   söyleyebilirim.

Kısaca: yapısal gözlemleri eylem köklerinde tutuyor ama bunlar bilinen şeyler; anlamla ilgili asıl iddiası bu
veriyle ne doğrulanabiliyor ne yanlışlanabiliyor; bir tümcesi (ek köksese uyar) yazıldığı biçimiyle yanlış.

Ham sayılar: `kokses-sinama.json`.
