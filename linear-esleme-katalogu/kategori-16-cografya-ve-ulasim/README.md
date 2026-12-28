**Proje:** `P-PAT-6` — SkillPack v3.0.0 — Açık Lisanslı Linux Eşleme Kataloğu
**Koordinatör Alanı:** `Diğer görevler` (`PAT-260`) → `Veri` / `Matematik` · **Görev Aralığı:** `16.1`–`16.10` (10 görev)

> [!NOTE]
> `SKILLPACK_STANDARDI-v3.0.0.md` (§4.4 ve Ek A) uyarınca paket içine (`scope: "skill"`) alınan üçüncü taraf kod/bileşenler yalnız `MIT`, `BSD-2-Clause`, `BSD-3-Clause`, `Apache-2.0`, `ISC`, `PSF-2.0` ve `Python-2.0` lisanslarını taşıyabilir (`GPL`/`LGPL`/`AGPL` yalnız §4.6 sistem/ortam katmanında kalabilir).

## Kategori Görev Eşleme Tablosu (10 Görev)

| \# | Görev | SkillPack İçi İzinli Çekirdek (`SP03` Uyumlu) | 40 Yıllık Klasik / Bitmiş Linux & Unix Uygulaması |
| -- | -- | -- | -- |
| 16.1 | Harita görüntüleme | **MapLibre GL** (`BSD-3-Clause`), **Leaflet** (`BSD-2-Clause`), **Folium** (`MIT`) | **UMN MapServer** (`MIT`, 1994 Minnesota Üniv. C harita sunum motoru klasiği) |
| 16.2 | Harita düzenleme | **pyosmium** (`BSD-2-Clause`, OSM `.pbf`/`.osm` işleme), **iD Editor** (`ISC`), **Shapely** (`BSD-3-Clause`) | **GDAL / OGR (**`ogr2ogr`**)** (`MIT`, 1998 vektör harita dönüştürme ve düzenleme) |
| 16.3 | Konum belirleme | **GeoPy** (`MIT`), **pynmea2** (`MIT`, GNSS NMEA), çevrimdışı GeoNames indeksleyici (`MIT`) | **gpsd** (`BSD-2-Clause`, 1997 Eric S. Raymond & Remco Treffkorn Unix GPS/konum servisi klasiği) |
| 16.4 | Rota planlama | **OSRM** (`BSD-2-Clause`), **Valhalla** (`MIT`), **OSMnx** (`MIT`) + **NetworkX** (`BSD-3-Clause`) | **OSRM** (`BSD-2-Clause`) |
| 16.5 | Mesafe hesaplama | **GeographicLib** (`MIT`, Charles Karney WGS84 jeodezik çözüm), **pyproj** (`MIT`) | **USGS** `geod` **(PROJ)** (`MIT`, 1980'ler Gerald Evenden elipsoidal mesafe hesaplayıcı) |
| 16.6 | Coğrafi veri işleme | **DuckDB Spatial** (`MIT`), **GeoPandas** (`BSD-3-Clause`), **GDAL** (`MIT`) | **GDAL** (`MIT`, 1998) |
| 16.7 | Uydu görüntüsü işleme | **Rasterio** (`BSD-3-Clause`), **rioxarray** (`Apache-2.0`), **scikit-image** (`BSD-3-Clause`) | **CNES Orfeo ToolBox (OTB)** (`Apache-2.0`, 2006 Fransız Uzay Ajansı uydu görüntüsü işleme C++ klasiği) |
| 16.8 | Arazi analizi | **pysheds** (`MIT`, DEM su havzası/akış), **xarray-spatial** (`MIT`, eğim/bakı/viewshed), **PDAL** (`BSD-3-Clause`, LiDAR) | **GDAL** `gdaldem` (`MIT`, 1998 eğim, bakı, kabartma gölgelendirme) |
| 16.9 | Ulaşım planlama | **gtfs-kit** (`MIT`, toplu taşıma GTFS), **OR-Tools VRP** (`Apache-2.0`), **UXsim** (`MIT`, trafik simülasyonu) | **TRANSIMS** (NASA/LANL açık kaynak, 1995 Los Alamos ulaşım simülasyon sistemi klasiği) |
| 16.10 | Hava durumu takibi | **MetPy** (`BSD-3-Clause`, Unidata meteoroloji), **xarray** (`Apache-2.0`, GRIB/NetCDF) | **Unidata NetCDF** (`BSD-3-Clause`, 1988 atmosfer verisi standardı), **python-metar** (`BSD-2-Clause`, 2004 METAR çözücü), **wego** (`ISC`) |

## Doğrulama ve Paketleme Kontrol Listesi

- [ ] **SP03 (§4.4 / §4.6):** 10 görevin sabit commit/sürüm tam lisans metinlerinin doğrulanması
- [ ] **SP05:** Her görev için tek iş/tek görev JSON Schema Draft 2020-12 sözleşmeleri ve deterministik `pytest` kabul testleri
- [ ] **SP08:** Tekrarlanabilir SkillPack paketlemesi ve Koordinatör zincir entegrasyonu