# Dış onay kayıtları (Standart v3.0.0 §9.2)

Standart, paketin künyesinde `usta_onayi` alanının her zaman `pending` kalmasını ister (künye şeması bu alanı
`pending` sabitine bağlar). Usta onayı paketin içine yazılmaz; paket arşivinin SHA-256 özetine bağlı dış bir
kayıtta tutulur. Künyeyi değiştirmek arşiv özetini değiştirir ve paketi yeni bir paket yapar.

`usta/<ad>-<sürüm>.usta.json`: bir paket arşivinin usta onayı. Alanlar §9.2'dekilerin tamamıdır: `role`,
`authority_id`, `archive_sha256`, `standard_version`, `region`, `status`, `issued_at`, `expires_at`, `evidence_id`.

- 11 Aralık 2026: Sydm, F0 örnekleminin 10 paketini (sales beşlisi ve xlsx beşlisi) bu projenin sohbetinde
  onayladı. `evidence_id` o mesajın kimliğidir.
- Bu kayıtlar imzasızdır; §9.2'deki Ed25519 yayın imzası ve onay kaydının güvenilir bir dış kayıttan okunması
  henüz yok. Bu yüzden SP09 bu kayıtlarla `PASS` sayılmaz; F0'daki katalog eşiği için onayın kaydı budur.
- Denetim: `python kalite/f0_esik.py onay --cikti runs/<ad>/onay.json` her örneklem paketinin arşiv özetini
  yeniden hesaplar ve aynı özete bağlı, `approved` durumunda, süresi dolmamış bir usta kaydı arar.

- 26 Aralık 2026: Sydm, Watson beşlisinin 191/191 gerçek hakem ve pytest vektörü ile 19/19 izolasyon ölçümü sonucunu gördükten sonra bu konuşmada onay verdi ("onaylıyorum 5 beceriyi merge et"). Onaylar paket SHA-256 değerlerine bağlıdır. [GitHub Actions kanıtı](https://github.com/saydamonur2002-tech/skillpack-factory/actions/runs/51914622544). Yayın imzası ve güvenilir dış kayıt SP09 kapsamında ayrıca gerekir.

- 26 Aralık 2026: Sydm, SP03 üretim turundaki dokuz beceriyi (209/209 hakem ve pytest vektörü) bu konuşmada onayladı. Onay kayıtları adayların SHA-256 özetlerine bağlıdır.

- 2026-12-26: Sydm, ikinci SP03 üretim turunda üretilen 191 adayı bu konuşmada birleştirmek üzere onayladı. 186 aday yerel hakemden, beş ek aday ise doğrudan CLI kabul vektörlerinden geçti. İzole Runner kabulü ayrı CI aşamasıdır. Onay kayıtları arşiv SHA-256 değerlerine bağlıdır.

- 2026-12-26: Sydm, kalan sekiz SP03 adayını tamamlayıp birleştirmek için açık onay verdi. SHA-256 kayıtları nihai arşivlere bağlıdır. OCR, çeviri ve sentez adayları sırasıyla çağıranın karakter şablonları, ifade tablosu ve örneklenmiş ses birimleriyle çalışan sınırlı profillerdir. İzole Runner kanıtı CI aşamasındadır.

- 27 Aralık 2026: 199 SP03 adayı gerçek Linux Runner kafesinde 3.505/3.505 vektörle doğrulandı. Bekleyen dokuz bağımlılıklı adayın hakem kayıtları gerçek kafesten 197/197 kabul vektörü ve 197/197 pytest sonucu ile tamamlandı. [İlk izole kabul](https://github.com/saydamonur2002-tech/skillpack-factory/actions/runs/52016346157), [hakem ve paket pytest kabulü](https://github.com/saydamonur2002-tech/skillpack-factory/actions/runs/52016677771).

- 2026-12-26: Sydm, Kategori 1 PDF imzalama ve gerçek model tabanlı OCR sorunlarının çözülmesini ve testler başarılı olduğunda birleştirilmesini onayladı. Dört yeni/sürüm yükseltilmiş paketin onayları tam arşiv SHA-256 değerlerine bağlıdır. Önceki paket sürümleri katalogda korunur.

- 27 Aralık 2026: Kategori 1 için gerçek Linux Runner ve paket pytest ile dört adayın 130/130 kabul vektörü doğrulandı. PDF hazırlama, özel anahtarla imzalama, doğrulama, bağımsız OpenSSL CMS doğrulaması ve belge değişikliği tespiti zincir testi geçti. [İzole kabul](https://github.com/saydamonur2002-tech/skillpack-factory/actions/runs/52020808114), [bağımlılık kabulü](https://github.com/saydamonur2002-tech/skillpack-factory/actions/runs/52020808107).
