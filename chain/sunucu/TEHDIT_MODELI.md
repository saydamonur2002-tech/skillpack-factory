# F8 — Tehdit modeli ve izolasyon tasarımı (PAT-47)

Kapsam: Skill Runner'ın paket işçisini çalıştırdığı yer (kafes, `skillchain/kafes.py`) ve işleri HTTP ile başlatan
sunucu (`skillchain/sunucu.py`). Dayanak Standart v3.0.0 §5.3 ve §6; standarda kural eklenmedi. Aşağıdaki her
azaltımın yanında onu ölçen test veya kanıt koşusu yazılıdır.

## Korunan varlıklar

| Varlık | Neden önemli |
| --- | --- |
| Ana makine dosyaları, kimlik bilgileri, ev dizinleri | §6: işçiye görünmemeli. |
| Paket çalışma kopyası ve katalog | Bütünlüğü bozulursa sonraki çağrı başka kod çalıştırır. |
| Kullanıcı iş verisi (CSV, sonuçlar) | Başka kimliğe, kayda veya ağa sızmamalı. |
| Erişim anahtarları | Ele geçerse iş başlatılır ve sonuç okunur. |
| Makinenin işlemci, bellek, disk ve süreç kapasitesi | Tek çağrı bütün sunucuyu kilitlememeli. |

## Tehdit aktörleri

1. **Güvenilmeyen paket kodu.** Dış kaynaktan gelen veya bozulmuş bir paketin `tool/main.py`'si. Kodu istediği
   gibi yazar; Python yorumlayıcısının yapabildiği her şeyi dener (ctypes ile doğrudan sistem çağrısı dahil).
2. **Kötü niyetli veya hatalı istemci.** Sunucuya istek atan, anahtarı olmayan ya da başka kimliğin anahtarını
   taşıyan taraf; bozuk, büyük veya beklenmedik gövde gönderir.
3. **Yerel kullanıcı / ağ komşusu.** Sunucunun dinlediği porta erişebilen başka süreç.

Kapsam dışı: makinede kök yetkisi olan saldırgan; çekirdek açığı kullanan saldırgan (aşağıda artık risk);
fiziksel erişim.

## Tehditler ve azaltımlar

### T1 — Dosya sistemi erişimi (ana makine dosyasını okuma/yazma, paket kodunu değiştirme)

- İşçi yeni bir mount ad alanında boş tmpfs köke `pivot_root` ile geçer; eski kök ayrılır (`MNT_DETACH`).
- Görünen yollar yalnız: `/beceri` (paket, salt okunur), `/usr` ve ona bağlı `/bin` `/lib` `/lib64` `/sbin`
  (salt okunur), Python işçisinde yorumlayıcının sanal ortamı kendi yolunda (salt okunur; örn. `/home/...venv`, `/home` altında başka bir şey yok), `/dev` içinde `null zero random
  urandom`, boyutu 16 MiB olan `noexec` `/tmp` ve `/ev` (HOME). Kök kurulumdan sonra salt okunur yeniden bağlanır.
- `/proc`, `/sys`, `/etc`, `/root`, `/run`, ana makinenin `/tmp`'si ve `/dev/shm` yoktur. Yerel ELF işçisi `/usr`'ı da görmez.
- Ölçüm: `kok_yalniz_izinli`, `ana_makine_dosyasi_gorunmez` (Runner'ın her ölçümde ürettiği rastgele işaret dosyası),
  `gizli_yollar_yok`, `kok_yazilamaz`, `usr_yazilamaz`, `paket_yazilamaz`, `gecicide_calistirma_yok`.
- Test: `KacisTest.test_kacis_denemelerinin_hepsi_engellenir` (herkese açık 0666 bir ana makine dosyası bile okunamaz
  ve değişmez), `test_gecici_alan_boyut_sinirli`.

### T2 — Ağ erişimi ve dışarı veri sızdırma

- Ayrı ağ ad alanı (yalnız kapalı geri döngü). Seccomp süzgeci `socket` çağrısını reddeder (AF_UNIX dahil);
  ana makinedeki Unix soketlerine de ulaşılamaz.
- Ölçüm: `ag_soketi_yok`, `ag_baglantisi_yok`. Test: `ag_tcp`, `ag_udp`, `unix_soket` denemeleri.

### T3 — Yetki yükseltme ve kafesten kaçış

- İşçi `nobody` (65534), ek grup yok; sınırlama (bounding) yetki kümesi tamamen boşaltılır; `no_new_privs` açık
  (setuid ikililer işe yaramaz). Bütün bağlar `nosuid`.
- Ayrı pid, IPC ve UTS ad alanları: ana makine süreçleri görünmez, sinyal gönderilemez; pid 1 kafes gözetmenidir
  (kök, işçi ona sinyal gönderemez).
- Seccomp (x86_64 dışı mimari: süreç öldürülür) şu çağrıları reddeder: `mount`, `umount2`, `pivot_root`, `chroot`,
  `unshare`, `setns`, ad alanı bayraklı `clone`, `clone3` (ENOSYS), `ptrace`, `process_vm_*`, `bpf`,
  `perf_event_open`, `userfaultfd`, `io_uring_*`, `keyctl`/`add_key`/`request_key`, modül yükleme, `kexec`,
  `reboot`, saat değiştirme, `open_by_handle_at`, yeni mount API'si ve `personality`.
- Ölçüm: `kullanici_nobody`, `ek_grup_yok`, `no_new_privs`, `yetki_kumesi_bos`, `ad_alani_kurulamaz`,
  `mount_yapilamaz`. Test: `kok_kullanici_ol`, `kullanici_ad_alani`, `ag_ad_alani`, `mount`, `chroot`, `ptrace`,
  `pid1_oldur` denemeleri.

### T4 — Kaynak tüketimi (bellek, işlemci, süreç, çıktı, disk)

| Kaynak | Sınır | Uygulayan | Sonuç |
| --- | --- | --- | --- |
| Duvar saati | künye `wall_ms`, en çok 10 000 ms | Runner; süre dolunca süreç grubu + cgroup'taki her süreç öldürülür, pid ad alanı kapanır | `TIMEOUT` |
| Bellek | künye `memory_bytes` | cgroup `memory` (v1) ya da `memory.max` (v2) (süreç ağacı + tmpfs); adres alanı rlimit'i yalnız geniş yedek | OOM → `RESOURCE_LIMIT`, neden `memory_limit` |
| Süreç sayısı | künye `processes` | cgroup `pids` (v1 ya da v2) | ihlal → `RESOURCE_LIMIT`, neden `process_limit` |
| İşlemci | künye `cpu_ms` | `RLIMIT_CPU` | `RESOURCE_LIMIT`, neden `cpu_limit` |
| Çıktı | künye `output_bytes` | Runner stdout'u sınır+1 bayta kadar okur, aşınca öldürür | `RESOURCE_LIMIT`, neden `output_too_large` |
| Geçici disk | 16 MiB `/tmp` ve `/ev` | tmpfs boyutu | yazma `ENOSPC` |
| Çekirdek dökümü | 0 | `RLIMIT_CORE` | — |

Gözetmenin doğruladığı süreç/bellek ihlali, işçinin kendi yanıtından önceliklidir (§5.3 adım 5). Oturumdan kopan
(`setsid`) alt süreçler de pid ad alanıyla birlikte ölür; çağrıdan sonra hiçbir işçi süreci ve cgroup kalmaz.
Testler: `test_surec_siniri_kaynak_ihlali`, `test_bellek_siniri_kaynak_ihlali`, `test_cikti_tasmasi_sinirda_kesilir`,
`test_kacak_alt_surec_kalmaz`, `test_zaman_asiminda_surec_agaci_olur`, `test_es_zamanli_cagrilar_ayri_kafeste`.

Sunucu tarafında: istek gövdesi en çok 256 KiB, `Content-Length` zorunlu (parçalı gövde reddedilir), bağlantı
başına 10 sn zaman aşımı, kuyruk en çok 8 iş, kimlik başına en çok 4 bitmemiş koşu, 2 eş zamanlı işçi iş parçacığı.

### T5 — Sır ve iş verisi sızıntısı

- İşçi ortam değişkenlerini devralmaz; yalnız `PATH LANG LC_ALL HOME TMPDIR TZ PYTHONHASHSEED PYTHONDONTWRITEBYTECODE`.
  Test: `ortam_degiskeni_sizintisi`.
- İşçi stderr'i atılır; çağrı teşhisi yalnız neden etiketi, çıkış kodu ve bayt sayısıdır (F6). Koşu kaydı F6'daki
  gibi maskelenir.
- Sunucu erişim kaydı yalnız yöntem, yol kalıbı (koşu kimliği `<id>` olur), durum kodu ve kimlik adını yazar;
  gövde, anahtar ve istemci adresi yazılmaz. Durum yanıtı hata sınıfı/kodu/nedenini verir, girdi değerini vermez.
  Test: `test_yetkili_demo_kosusu`, `test_hatali_girdi_kosusu_guvenli_doner`.
- Anahtarlar dosyada yalnız SHA-256 özetiyle durur (dosya 0600); düz anahtar üretimde bir kez yazılır.
  Test: `test_anahtar_dosyada_duz_durmaz`.

### T6 — Yetkisiz veya başka kimlik adına işlem

- `/v1/saglik` dışındaki her uç `Bearer` anahtar ister; karşılaştırma sabit sürelidir (`hmac.compare_digest`,
  bütün kayıtlar taranır). Kapsamlar: `kosu:baslat`, `kosu:oku`.
- Koşu kimliği 128 bit rastgeledir; başka kimliğin koşusu `404` döner (varlığı da sızmaz), iptal edilemez.
- Testler: `test_yetkisiz_istekler_reddedilir`, `test_kapsam_yoksa_yasak`, `test_yetkili_demo_kosusu`.

### T7 — İstekle kod, plan veya yol seçtirme

- İstek yalnız sunucu yapılandırmasındaki iş kimliğini seçebilir. Her iş plan dosyası + SHA-256 ile sabittir; açılışta
  özet ve plan bağlantıları doğrulanır. Plan, paket, yol, komut veya yorumlayıcı istekten gelmez (§5.3 adım 1).
- Gövde katı JSON (BOM yok, yinelenen anahtar yok), istek şeması `additionalProperties: false`; girdiler planın
  bildirdiği şemaya göre ayrıca doğrulanır.
- Test: `test_govde_dogrulama`, `test_bilinmeyen_uc_ve_yontem`.

### T8 — Sunucunun dışarıya açılması

- Sunucu yalnız geri döngü adresinde (127.0.0.1, ::1) dinler; başka adres verilirse başlamaz. TLS yok, bu yüzden
  ağa açılması bu prototipte yasak. Test: `test_yalniz_geri_dongu_adresi`.

## İzin varsayılanları

Her şey kapalıdır; yalnız aşağıdakiler açıktır.

| Yetenek | Varsayılan |
| --- | --- |
| Paket kökünü okuma | açık (salt okunur) |
| `/usr` ve yorumlayıcı ortamını okuma | Python işçisinde açık; yerel ELF işçisinde kapalı |
| `/tmp`, `/ev` yazma | açık, 16 MiB, `noexec` |
| Ağ, soket | kapalı |
| Ana makine dosyaları, `/proc`, `/sys`, `/etc` | kapalı (görünmez) |
| Süreç açma | künye `processes` kadar |
| Yetki, setuid, ad alanı, mount, ptrace | kapalı |
| Sunucu ucu | `/v1/saglik` hariç anahtar + kapsam |

## Kabul kapısı: ölç, sonra çalıştır

Runner her paket hazırlığında (önbellekli değil, paket başına) zararsız kontrol programını işçiyle aynı kafeste,
aynı sınırlarla çalıştırır ve 19 denetimin hepsini bekler. Biri bile tutmazsa ya da kafes kurulamazsa (cgroup yok,
ad alanı açılamıyor, kök yetkisi yok) `RUNNER_UNAVAILABLE` döner ve işçi hiç başlamaz. Eski, zayıf yalıtıma geri
düşme yoktur. Sunucu açılışta da ölçer; geçmezse koşu isteklerini `503 YALITIM_YOK` ile reddeder.
Testler: `KabulKapisiTest` (üç durum, işçi sayısı 0), `test_yalitim_yoksa_kosu_ertelenir`,
`test_gercek_olcum_basarisizsa_kapi_kapali`. Kanıt: `runs/f8-yalitim/olcum.json`.

## Artık riskler

1. **Ortak çekirdek.** Kafes, ad alanı + seccomp + cgroup yalıtımıdır; sanal makine değildir. Çekirdek açığı
   kafesi aşabilir. Seccomp en riskli yüzeyleri (io_uring, BPF, kullanıcı ad alanı, userfaultfd) kapatır ama
   izin listesi değil yasak listesidir. Daha güçlü yalıtım (gVisor, Firecracker vb.) yeni araç kurmayı gerektirir.
2. **Kök gereksinimi.** Runner kafesi kurmak için kök yetkisiyle çalışır; Runner'ın kendisindeki hata kök
   yetkisinde olur. İşçi ise hiçbir yetki taşımaz.
3. **cgroup gerekir.** v1'de `pids` ve `memory` hiyerarşileri, v2'de bu iki denetleyicinin etkin olması gerekir;
   ikisi de yoksa kafes kurulamaz ve kapı kapalı kalır (güvenli tarafta). v2 desteği F0 ölçümünde eklendi.
4. **Yalnız x86_64.** Seccomp programı x86_64 sistem çağrı numaralarıyla yazıldı; başka mimaride kafes süreci öldürür.
5. **`/usr` görünür.** Python işçisi ana makinenin `/usr` ağacını okuyabilir (sır içermez ama sürüm bilgisi verir).
6. **Sunucu prototip.** TLS yok, anahtar iptali dosyayı düzenleyip sunucuyu yeniden başlatmakla olur, koşu kayıtları
   bellekte ve yeniden başlatınca kaybolur, istek hız sınırı yalnız kuyruk sınırıdır.
7. **Yan kanallar.** Zamanlama ve önbellek yan kanalları ele alınmadı.
8. **Windows'ta yerel dinleme açık.** Windows kafesi (AppContainer) işçinin 127.0.0.1 üzerinde dinleyici açmasını
   engellemiyor; `dinleme_yok` ölçümü Windows'ta tutmuyor. Dışarıya ve yerele bağlantı kapalı. Bu ölçüm ölçülür ve
   raporlanır (`bilinen_aciklar`) ama Runner'ı kapatmaz: Skillpack 3.0 §1 "pakette ağ dinleyicisi bulunamaz"
   kuralını Windows'ta kafes değil paketin kendisi taşır. Paket tek işlev, SKILL.md ve manifestten oluşur;
   dinleyici açmamak üreticinin sorumluluğudur. Linux ve macOS'ta dinleme kafesle kapalıdır.
