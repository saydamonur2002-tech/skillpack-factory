# Kaynak

Usta (23 Aralık 2026): "Al o arşivi". Bunu, aramada bulunan MEB arşiv deposu olarak okudum.

| Alan | Değer |
| --- | --- |
| Depo | https://github.com/yaso09/MEB-Arsiv |
| Commit | db353204561393feeb251592184437e487593f77 |
| Depo lisansı | GPL-3.0 (tam metin `LICENSE`) |
| Alınan | `ogm_materyal/sorular.json` (bayt bayt kopya) |
| Alınmayan | `logs.json`, `progress.json` (deponun kendi toplama kayıtları) |

Depoda yazdığının aksine ders kitabı yoktur. İçerik 287 çoktan seçmeli sorudur (hepsi 5 şıklı), her biri
`id`, `question`, `choices`, `answer` alanlarıyla.

Bilinmesi gerekenler:

- **Kademe ve ders bilgisi yok.** Soruların hangi sınıfa ya da derse ait olduğu yazmıyor; ben de atamadım.
- **Yazı bozuk.** Birçok sözde ö ve ü harfleri düşmüş ("k lt r", "reme rneği"). Düzeltilmedi.
- **Lisans.** GPL-3.0, Skillpack standardının izinli lisans listesinde (MIT, BSD, Apache-2.0, ISC, PSF) yok;
  bu dosya standart bir pakete giremez. Ayrıca sorular MEB'indir; deponun GPL beyanı MEB'in iznini göstermez.
- Bu dosya burada yalnız ustanın isteğiyle, sınama girdisi olarak durur; hiçbir beceri onu okumuyor.
