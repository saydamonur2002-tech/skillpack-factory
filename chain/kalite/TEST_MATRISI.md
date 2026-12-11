# F10 test matrisi (PAT-52, PAT-95)

Her kabul maddesi en az bir test kimliğine bağlıdır. Test kimliği `dosya.Sınıf.test_adı` biçimindedir ve
`chain/tests/` altındadır. Hepsi tek komutla koşar (`kalite/regresyon.py`); koşu kayıtları `runs/f10-regresyon-*`.

Seviyeler: **birim** (tek işlev), **sözleşme** (şema, protokol, paket künyesi), **zincir** (Runner ve yürütücü,
gerçek işçiyle), **entegrasyon** (sunucu, servis, kafes, ortam), **güvenlik** (sır, yalıtım, lisans, köken),
**uçtan uca** (test CSV'sinden XLSX'e komut satırıyla).

## Altın veriler

| Altın | Nerede | Denetleyen |
| --- | --- | --- |
| Test CSV'si ve beklenen aylık toplamlar (PAT-123) | `fixture/sales.csv`, `fixture/expected_monthly_totals.json` | `kalite/altin.json`, `test_chain.FixtureTest` |
| Katalog arşivleri (0.1.0, 0.1.1, deneysel C, API paketi) | `catalog*/` | `kalite/altin.json` (SHA-256) |
| Planlar | `plans/*.plan.json`, `plans/bozuk/` (17 bozuk plan) | `kalite/altin.json`, `test_chain.PlanValidationTest` |
| Çalışma bağımlılıkları | `requirements-runtime.txt` | `kalite/altin.json`, kapı D-KILIT |
| Uçtan uca XLSX | `bc9bdcf2…c4d5` | regresyon `altin.uctan_uca`, `test_f10.AltinCikti` |
| ECMA-262 desen vektörleri | `tests/veri/ecma_node.json` | `test_sozlesme.PatternTest` |

## F5 — Zincir yürütme ve plan tanımı (PAT-11)

| Kabul maddesi | Seviye | Test kimliği |
| --- | --- | --- |
| CSV→aylık toplam→XLSX test verisinde doğru sonuç verir | birim | `test_chain.FixtureTest.test_fixture_matches_pat123`, `test_chain.FixtureTest.test_expected_totals_independent` |
| (aynı) | uçtan uca | `test_chain.ChainRunTest.test_full_run_matches_expected`, `test_f10.AltinCikti.test_normal_veri_altin_xlsx`, regresyon `altin.uctan_uca/aylik-satis.xlsx` |
| Hatalı bağlantı çalıştırmadan önce reddedilir (kabul kapısı) | sözleşme | `test_chain.PlanValidationTest.test_every_broken_plan_is_rejected_before_run`, `test_chain.PlanValidationTest.test_good_plan_passes` |
| (aynı) | zincir | `test_chain.ChainRunTest.test_missing_start_input_runs_nothing`, `test_f10.BozukPlanVeKomut.test_planin_bildirmedigi_girdi_reddedilir`, `test_f9.ZincirTest.test_bozuk_planda_servise_istek_gitmez` |
| Hatadan sonra sonraki adım çalışmaz | zincir | `test_chain.ChainRunTest.test_stops_after_error` |
| Girdi hatası işçi açmaz, bilinmeyen paket Runner hatasıdır | sözleşme | `test_chain.RunnerContractTest.test_input_errors_open_no_worker`, `test_chain.RunnerContractTest.test_unknown_package_is_runner_error` |

## F6 — Hata yönetimi ve izlenebilirlik (PAT-12)

| Kabul maddesi | Seviye | Test kimliği |
| --- | --- | --- |
| Her adım sonucu izlenir (koşu kimliği, olay günlüğü) | zincir | `test_f6.TraceTest.test_all_events_share_run_id`, `test_f6.TraceTest.test_two_runs_have_different_ids` |
| Hatalı adım ve nedeni anlaşılır raporlanır | zincir | `test_f6.TraceTest.test_report_names_failed_step`, `test_f6.TraceTest.test_rejected_plan_report_skips_all`, `test_f10.BozukCsv.test_her_bozuk_csv_kontrollu_durur` |
| Hata sınıfları ve iptal | zincir | `test_f6.ErrorClassTest.*` (zaman aşımı, bozuk çıktı, çökme, sessiz çıkış, iptal, sabit protokol metinleri) |
| Yeniden deneme sınırlı, girdi hatası denenmez, yan etki tekrarlanmaz | zincir | `test_f6.RetryTest.*` |
| Gizli veri ve sırlar loglarda maskelenir (kabul kapısı) | güvenlik | `test_f6.PrivacyTest.test_secret_not_in_log_or_report`, `test_f6.PrivacyTest.test_secret_not_leaked_on_failure`, `test_f6.PrivacyTest.test_scrub_masks_patterns_and_exact_values`, `test_f6.PrivacyTest.test_report_leak_check_cli`, `test_chain.ChainRunTest.test_log_holds_no_business_data` |

## F7 — Dil ve ekosistem adaptörleri (PAT-19)

| Kabul maddesi | Seviye | Test kimliği |
| --- | --- | --- |
| İki çalışma ortamından beceriler ortak sözleşmeyle zincire bağlanır | sözleşme | `test_f7.ParityTest.*`, `test_sozlesme.PatternTest.*`, `test_sozlesme.JsonTest.*`, `test_sozlesme.RunnerTest.*` |
| (aynı) | zincir | `test_f7.MixedChainTest.test_mixed_chain_matches_python_chain`, `test_f7.MixedChainTest.test_mixed_plan_needs_experimental_catalog` |
| Adaptör seçimi ve ortam denetimi | birim | `test_f7.AdapterTest.*` |
| Yeniden üretilebilir paket, üçüncü taraf kodu yok | güvenlik | `test_f7.BuildTest.*`, `test_sozlesme.PackageTest.*` |
| Gerçek fayda yoksa çok dilli hedef küçültülür (kabul kapısı) | karar | Test değil, kapanış kararı PAT-19 açıklamasında |

## F8 — Sunucu ve izolasyon (PAT-18)

| Kabul maddesi | Seviye | Test kimliği |
| --- | --- | --- |
| İzinli işler izole çalışır; ağ ve dosya erişimi kapalı varsayılan | güvenlik | `test_f8.OlcumTest.test_butun_olcumler_gecer`, `test_f8.KacisTest.test_kacis_denemelerinin_hepsi_engellenir` |
| Kaynak sınırları (süreç, bellek, çıktı, süre, geçici alan) | entegrasyon | `test_f8.KacisTest.*` |
| Sandbox sağlanamıyorsa çalıştırma ertelenir (kabul kapısı) | güvenlik | `test_f8.KabulKapisiTest.*`, `test_f8.SunucuTest.test_yalitim_yoksa_kosu_ertelenir`, `test_f8.SunucuTest.test_gercek_olcum_basarisizsa_kapi_kapali` |
| Sunucu API'si ve erişim kontrolü | entegrasyon | `test_f8.SunucuTest.*` |

## F9 — API ve servis bağlantıları (PAT-16)

| Kabul maddesi | Seviye | Test kimliği |
| --- | --- | --- |
| En az ayrıcalıkla erişim | güvenlik | `test_f9.KimlikTest.test_en_az_ayricalik_kapsam_disi_anahtar_reddedilir`, `test_f9.YapilandirmaTest.test_izin_listesi_ve_adres_kurallari`, `test_f9.YapilandirmaTest.test_tanimsiz_uc_aga_cikmaz` |
| Sırlar loglanmaz | güvenlik | `test_f9.KimlikTest.test_anahtar_hicbir_ciktida_gorunmez`, `test_f9.ZincirTest.test_gizli_girdinin_yanit_ozeti_yazilmaz`, kapı `D-SIR` (`test_kapi.KapiTestleri.test_ekilmis_token_kritik`) |
| Ücretli serviste harcama tavanı ve kota zorunlu (kabul kapısı) | sözleşme | `test_f9.YapilandirmaTest.test_ucretli_serviste_tavan_ve_kota_zorunlu`, kapı `D-SERVIS` (`test_kapi.KapiTestleri.test_servis_satir_ici_kimlik_ve_tavansiz_ucret`) |
| (aynı) | entegrasyon | `test_f9.KotaTest.test_harcama_tavani_gonderilen_her_istegi_sayar`, `test_f9.KotaTest.test_yerel_kota_doldugunda_istek_gitmez_ve_kalicidir`, `test_f9.KotaTest.test_eszamanli_cagrilar_kotayi_asamaz` |
| Zaman aşımı, 429, iptal, sınırlar | entegrasyon | `test_f9.KotaTest.*`, `test_f9.SinirTest.*` |
| Servis verisiyle zincir | zincir | `test_f9.ZincirTest.test_servisten_gelen_csv_ile_zincir`, `test_f9.ZincirTest.test_servis_hatasinda_adim_calismaz` |

## F10 — Kalite, lisans ve güvenlik (PAT-21)

| Kabul maddesi | Seviye | Test kimliği |
| --- | --- | --- |
| Test sonucu iddiası log ve tekrar çalıştırma ile desteklenir (kabul kapısı) | uçtan uca | `kalite/regresyon.py` iki koşu (`runs/f10-regresyon-1`, `-2`) ve `--karsilastir` |
| PAT-52: her kabul kriteri test vakasına bağlı | — | bu belge |
| PAT-94: temiz checkout'ta aynı test raporu | uçtan uca | `runs/f10-regresyon-2` temiz çalışma kopyasında koştu; karşılaştırma `runs/f10-karsilastirma.json` |
| PAT-53: bozuk JSON/CSV kontrollü | zincir | `test_f10.BozukCsv.*`, `test_f10.BozukJsonRunner.test_bozuk_json_runner`, `test_f10.BozukPlanVeKomut.*` |
| PAT-53: aşırı boyut | zincir | `test_f10.AsiriBoyut.*` |
| PAT-53: zaman aşımı | entegrasyon | `test_f10.YarimKalanSurec.test_zaman_asiminda_surec_agaci_kalmaz`, `test_f6.ErrorClassTest.test_timeout`, `test_f8.KacisTest.test_zaman_asiminda_surec_agaci_olur` |
| PAT-53: eksik bağımlılık | entegrasyon | `test_f10.EksikBagimlilikVeBozukPaket.test_isci_python_yok`, `test_f10.EksikBagimlilikVeBozukPaket.test_bagimliliklari_eksik_isci_ortami`, `test_f10.EksikBagimlilikVeBozukPaket.test_kesik_ve_degistirilmis_arsiv` |
| PAT-53: yarım kalmış süreç; çökme zinciri sessizce geçmez | entegrasyon | `test_f10.YarimKalanSurec.test_sigkill_sonrasi_isci_kalmaz_ve_artik_temizlenir`, `test_f10.YarimKalanSurec.test_sigterm_kontrollu_iptal`, `test_f6.ErrorClassTest.test_process_crash` |
| PAT-57 / PAT-85: köken, lisans, bağımlılık, sır, izin ihlali taranır; örnek bulgu doğru aşamada yakalanır | güvenlik | `test_kapi.KapiTestleri.*` (14 ekilmiş kusur), `test_kapi.GercekDepo.test_gercek_depo_istisnalarla_gecer` |
| PAT-57 / PAT-96: bulgu listesi, önem, sahip, karar, gerekçeli istisna | güvenlik | `test_kapi.KapiTestleri.test_istisna_gerekceyle_isaretlenir`, `test_kapi.GercekDepo.test_gercek_depo_istisnalarla_gecer` (her bulguda gerekçe), rapor `runs/f10-regresyon-*/kapi.md` |

## F11 — İlk uçtan uca prototip

| Kabul maddesi | Test |
| --- | --- |
| PAT-55: senaryo başına başlangıç verisi ve kesin kabul sonucu | `test_f11.SenaryoDosyasi.test_planlar_gecerli_ve_veriler_var`, `test_f11.SenaryoDosyasi.test_fatura_beklenen_toplamlari_bagimsiz_hesap`, `test_f11.SenaryoDosyasi.test_hatali_dosya_yalniz_bir_tutarda_farkli` |
| PAT-15: en az bir senaryo yönergeyle tamamlanır | `test_f11.DemoKomutu.test_agsiz_senaryolar_eslesir`, `test_f11.DemoKomutu.test_xlsx_ozetleri_sabit`, `runs/f11-temiz-kurulum/` |
| PAT-15 kabul kapısı: desteklenen sınırlar açıkça gösterilir | `test_f11.SenaryoDosyasi.test_sinirlar_yazili`, `test_f11.DemoKomutu.test_rapor_ekrani_ve_dosyalar` |
| Kabul ölçütü gerçekten denetler | `test_f11.DemoKomutu.test_bozuk_beklenti_yakalanir`, `test_f11.DemoKomutu.test_durma_ayrintisi` |
| Ağ/anahtar koşulu yoksa istek gitmez | `test_f11.DemoKomutu.test_anahtarsiz_github_senaryosu_istek_gondermeden_atlanir` |
| PAT-54: kurulum denetimi ve hata giderme | `test_f11.DigerKomutlar.test_doktor_bu_ortamda_hazir`, `test_f11.DigerKomutlar.test_doktor_eksik_python_yol_gosterir` |
| Kök olmayan kullanıcıda koşmadan durur | `test_f11.DigerKomutlar.test_kok_olmayan_kullanici_kosmadan_durur` |
| PAT-58: sürüm ve bağımlılık listesi | `test_f11.DigerKomutlar.test_surum_listesi_katalogla_ayni` |
| Kayıtlarda sızıntı yok | `test_f11.DemoKomutu.test_kayitlarda_sizinti_yok` |
