/* SANAL TRANSISTOR skillpack: her transistor bellekte bir 0/1 hucresidir.
 * Teller baglanti skillpack'inin tablosundan (devre.bin, KALIP + kopya sayisi) okunur; bu program telleri degistirmez.
 * Tel tablosu acilmaz: kopya k'nin transistoru j icin tel, calisirken k*M + a[j] diye bulunur.
 * TABLO HUCRESI (devre.bin SBAG3): k teli ve 2^k bitlik tablosu olan hucre; yeni deger = tablo[sum tel_m << m].
 * Tablolar bir kez yuklenir, butun hucreler ve kopyalar paylasir. 2 telli hucrelerin yolu ayni kaldi.
 * Her transistor: iki giris teli (a, b) ve 4 hucrelik tablo. Yeni deger = tablo[2*b + a].
 * Yuk bellekte: durum dizisi + tel tablosu. Isi islemci yapar.
 *
 *   sanal <devre.bin> <girdi.bin> [beklenen.bin] [-c cekirdek] [-p azami_tur]
 *
 * Oturma: tur tur. Her turda butun transistorlerin yeni degeri ESKI durumdan hesaplanir (iki tampon),
 * sonra tamponlar yer degistirir. Hicbir hucre degismeyen ilk turda durulur. Turlar SIRALIDIR.
 * Bir tur icinde transistorler cekirdeklere bolunur; sonuc cekirdek sayisina bagli degildir.
 * Serit: bir hucre serit tane bagimsiz 0/1 tutar (64'luk kelimeler; 512'de AVX-512 ile 8 kelime birlikte).
 * serit=1 ise hucre gercekten 1 bittir (64 transistor bir kelimede), tek tek okunur.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <pthread.h>
#include <time.h>
#include <sys/resource.h>

static uint32_t N, NIN, NOUT, L, W, GEC, M, MG, MC, K; static uint8_t *T; static uint32_t *A, *B, *OUT;
/* M: kalip transistor, MG: kalip girisi, MC: kalip cikisi, K: kopya. N = K*M. */
static inline uint32_t giris_no(uint32_t n) { return n / MG * M + n % MG; }
static inline uint32_t cikis_no(uint32_t o) { return o / MC * M + OUT[o % MC]; }
typedef struct { uint32_t k, no, tel[24]; } Hucre; static Hucre *H; static uint8_t *TB[16]; static uint32_t NH, NT;
static inline uint64_t tablo_kelime(const Hucre *h, const uint64_t *s, size_t taban, uint32_t WW, uint32_t w) {
  uint64_t x[24]; for (uint32_t m = 0; m < h->k; m++) x[m] = s[(taban + h->tel[m]) * WW + w];
  const uint8_t *tb = TB[h->no]; uint64_t v = 0;
  for (uint32_t l = 0; l < 64; l++) { uint32_t i = 0; for (uint32_t m = 0; m < h->k; m++) i |= (uint32_t)(x[m] >> l & 1) << m;
    v |= (uint64_t)(tb[i >> 3] >> (i & 7) & 1) << l; }
  return v;
}
static inline uint64_t tablo_bit(const Hucre *h, const uint64_t *s, uint32_t taban) {
  uint32_t i = 0; for (uint32_t m = 0; m < h->k; m++) { uint32_t e = taban + h->tel[m]; i |= (uint32_t)(s[e >> 6] >> (e & 63) & 1) << m; }
  return TB[h->no][i >> 3] >> (i & 7) & 1;
}
static uint64_t *S0, *S1; static int CK = 4; static long AZAMI = 1000000;
static pthread_barrier_t BAR; static volatile int BITTI; static long TUR; static uint64_t DEG[64];

static double simdi(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec + t.tv_nsec * 1e-9; }
static void *oku(const char *yol, size_t *n) {
  FILE *f = fopen(yol, "rb"); if (!f) { perror(yol); exit(1); }
  fseek(f, 0, SEEK_END); *n = ftell(f); fseek(f, 0, SEEK_SET);
  void *p = malloc(*n); if (fread(p, 1, *n, f) != *n) { perror(yol); exit(1); } fclose(f); return p;
}
static inline uint64_t hucre(uint8_t t, uint64_t x, uint64_t y) {
  uint64_t m0 = -(uint64_t)(t & 1), m1 = -(uint64_t)(t >> 1 & 1), m2 = -(uint64_t)(t >> 2 & 1), m3 = -(uint64_t)(t >> 3 & 1);
  return (m0 & ~x & ~y) | (m1 & x & ~y) | (m2 & ~x & y) | (m3 & x & y);
}
#define KELIME(WW) do { uint32_t j = lo % M; size_t taban = lo - j; for (uint32_t i = lo; i < hi; i++, j++) { \
    if (j == M) { j = 0; taban += M; } if (j < MG) continue; \
    const uint64_t *x = s + (taban + A[j]) * WW, *y = s + (taban + B[j]) * WW; \
    uint64_t *z = d + (size_t)i * WW; uint8_t t = T[j]; \
    for (uint32_t w = 0; w < WW; w++) { uint64_t v = hucre(t, x[w], y[w]); deg |= v ^ s[(size_t)i * WW + w]; z[w] = v; } } } while (0)
#define KELIME_T(WW) do { uint32_t j = lo % M; size_t taban = lo - j; for (uint32_t i = lo; i < hi; i++, j++) { \
    if (j == M) { j = 0; taban += M; } if (j < MG) continue; \
    const uint64_t *x = s + (taban + A[j]) * WW, *y = s + (taban + B[j]) * WW; \
    uint64_t *z = d + (size_t)i * WW; uint8_t t = T[j]; \
    if (t == 0xF0) { for (uint32_t w = 0; w < WW; w++) { uint64_t v = tablo_kelime(&H[A[j]], s, taban, WW, w); \
        deg |= v ^ s[(size_t)i * WW + w]; z[w] = v; } continue; } \
    for (uint32_t w = 0; w < WW; w++) { uint64_t v = hucre(t, x[w], y[w]); deg |= v ^ s[(size_t)i * WW + w]; z[w] = v; } } } while (0)

static void *isci(void *arg) {
  int k = (int)(long)arg;
  uint32_t lo, hi;
  if (L == 1) { uint32_t kel = (N + 63) / 64, a = (uint32_t)((uint64_t)kel * k / CK), b = (uint32_t)((uint64_t)kel * (k + 1) / CK);
                lo = a * 64; hi = b * 64 > N ? N : b * 64; }
  else { lo = (uint32_t)((uint64_t)N * k / CK); hi = (uint32_t)((uint64_t)N * (k + 1) / CK); }
  for (;;) {
    const uint64_t *s = (TUR & 1) ? S1 : S0; uint64_t *d = (TUR & 1) ? S0 : S1; uint64_t deg = 0;
    if (L == 1 && !NH) {                                  /* 2 telli hucreler: 0.2'deki yol */
      uint32_t j = lo % M, taban = lo - j;
      for (uint32_t i = lo; i < hi; i++, j++) {
        if (j == M) { j = 0; taban += M; } if (j < MG) continue;
        uint32_t ai = taban + A[j], bi = taban + B[j];
        uint64_t x = s[ai >> 6] >> (ai & 63) & 1, y = s[bi >> 6] >> (bi & 63) & 1;
        uint64_t v = (T[j] >> (2 * y + x)) & 1, e = s[i >> 6] >> (i & 63) & 1;
        deg |= v ^ e; d[i >> 6] = (d[i >> 6] & ~(1ULL << (i & 63))) | (v << (i & 63));
      }
    } else if (L == 1) {                                  /* tablo hucresi de var */
      uint32_t j = lo % M, taban = lo - j;
      for (uint32_t i = lo; i < hi; i++, j++) {
        if (j == M) { j = 0; taban += M; } if (j < MG) continue;
        uint64_t v, e = s[i >> 6] >> (i & 63) & 1;
        if (T[j] == 0xF0) v = tablo_bit(&H[A[j]], s, taban);
        else { uint32_t ai = taban + A[j], bi = taban + B[j];
          uint64_t x = s[ai >> 6] >> (ai & 63) & 1, y = s[bi >> 6] >> (bi & 63) & 1; v = (T[j] >> (2 * y + x)) & 1; }
        deg |= v ^ e; d[i >> 6] = (d[i >> 6] & ~(1ULL << (i & 63))) | (v << (i & 63));
      }
    } else if (!NH) { if (W == 1) KELIME(1); else if (W == 8) KELIME(8); else KELIME(W); }
    else if (W == 1) KELIME_T(1); else if (W == 8) KELIME_T(8); else KELIME_T(W);
    DEG[k] = deg;
    pthread_barrier_wait(&BAR);
    if (k == 0) { uint64_t t = 0; for (int j = 0; j < CK; j++) t |= DEG[j]; TUR++; if (!t || TUR >= AZAMI) BITTI = t ? 2 : 1; }
    pthread_barrier_wait(&BAR);
    if (BITTI) return 0;
  }
}

int main(int c, char **v) {
  const char *dy = 0, *gy = 0, *by = 0;
  for (int i = 1; i < c; i++) {
    if (!strcmp(v[i], "-c") && i + 1 < c) CK = atoi(v[++i]);
    else if (!strcmp(v[i], "-p") && i + 1 < c) AZAMI = atol(v[++i]);
    else if (!dy) dy = v[i]; else if (!gy) gy = v[i]; else by = v[i];
  }
  if (!dy || !gy || CK < 1 || CK > 64) { fprintf(stderr, "kullanim: sanal <devre.bin> <girdi.bin> [beklenen.bin] [-c cekirdek] [-p azami_tur]\n"); return 1; }
  double t0 = simdi(); size_t n;
  uint8_t *dv = oku(dy, &n); size_t tel_disk = n; if (memcmp(dv, "SBAG2", 5) && memcmp(dv, "SBAG3", 5)) { fprintf(stderr, "devre.bin (SBAG2/3 kalip) degil\n"); return 1; }
  memcpy(&M, dv + 8, 4); memcpy(&MG, dv + 12, 4); memcpy(&MC, dv + 16, 4); memcpy(&K, dv + 20, 4);
  if ((uint64_t)M * K > 0xFFFFFFC0u) { fprintf(stderr, "cok buyuk\n"); return 1; }
  N = M * K; NIN = MG * K; NOUT = MC * K;
  T = dv + 24; { uint32_t *k = malloc((size_t)(2 * M + MC) * 4); memcpy(k, T + M, (size_t)(2 * M + MC) * 4); A = k; B = A + M; OUT = B + M; }
  size_t tablo_bayt = 0;
  if (!memcmp(dv, "SBAG3", 5)) {
    const uint8_t *q = T + M + (size_t)(2 * M + MC) * 4; uint32_t u;
    #define AL(x) (memcpy(&(x), q, 4), q += 4)
    AL(NH); H = calloc(NH, sizeof *H);
    for (uint32_t h = 0; h < NH; h++) { AL(H[h].k); AL(H[h].no); for (uint32_t m = 0; m < H[h].k; m++) AL(H[h].tel[m]); }
    AL(NT); for (uint32_t t = 0; t < NT; t++) { AL(u); TB[t] = (uint8_t *)q; q += ((size_t)1 << u) / 8; tablo_bayt += ((size_t)1 << u) / 8; }
  }
  uint8_t *gv = oku(gy, &n); uint32_t gadet; memcpy(&L, gv + 8, 4); memcpy(&gadet, gv + 12, 4); memcpy(&GEC, gv + 16, 4);
  if (gadet != NIN) { fprintf(stderr, "girdi sayisi %u, devrenin girisi %u\n", gadet, NIN); return 1; }
  if (L != 1 && L % 64) { fprintf(stderr, "serit 1 ya da 64'un kati olmali\n"); return 1; }
  uint32_t SB = L == 1 ? 1 : L / 8; W = L / 64;
  size_t kel = L == 1 ? (N + 63) / 64 : (size_t)N * W;
  S0 = aligned_alloc(64, (kel * 8 + 63) / 64 * 64); S1 = aligned_alloc(64, (kel * 8 + 63) / 64 * 64);
  if (!S0 || !S1) { fprintf(stderr, "bellek yok\n"); return 1; }
  memset(S0, 0, kel * 8);
  for (uint32_t i = 0; i < NIN; i++) {
    const uint8_t *p = gv + 20 + (size_t)i * SB;
    uint32_t e = giris_no(i);
    if (L == 1) { if (p[0] & 1) S0[e >> 6] |= 1ULL << (e & 63); }
    else memcpy(S0 + (size_t)e * W, p, SB);
  }
  memcpy(S1, S0, kel * 8);
  double t1 = simdi();
  pthread_barrier_init(&BAR, 0, CK); pthread_t th[64];
  for (int k = 1; k < CK; k++) pthread_create(&th[k], 0, isci, (void *)(long)k);
  isci(0);
  for (int k = 1; k < CK; k++) pthread_join(th[k], 0);
  double t2 = simdi();
  const uint64_t *S = (TUR & 1) ? S1 : S0;
  #define BIT(e, l) (L == 1 ? (S[(e) >> 6] >> ((e) & 63) & 1) : (S[(size_t)(e) * W + (l) / 64] >> ((l) % 64) & 1))
  uint64_t h = 1469598103934665603ULL;
  for (uint32_t o = 0; o < NOUT; o++) for (uint32_t l = 0; l < L; l++) { h ^= BIT(cikis_no(o), l); h *= 1099511628211ULL; }
  size_t tel = (size_t)M * 9 + (size_t)MC * 4, durum = kel * 8;
  struct rusage ru; getrusage(RUSAGE_SELF, &ru);
  printf("transistor   %u (giris %u, hesaplanan %u), cikis %u, serit %u, cekirdek %d\n", N, NIN, N - NIN, NOUT, L, CK);
  printf("kalip        %u transistor x %u kopya; tel tablosu bellekte %zu bayt, diskte devre.bin %zu bayt\n", M, K, tel, tel_disk);
  if (NH) printf("tablolar     kalipta %u tablo hucresi, %u ayri tablo, %zu bayt (bir kez, butun kopyalar paylasir)\n", NH, NT, tablo_bayt);
  printf("bellek       durum %zu bayt (%.2f MB) x 2 tampon, en cok RSS %.1f MB\n",
         durum, durum / 1e6, ru.ru_maxrss / 1024.0);
  printf("oturma       %s, %ld tur (sonuncusu degismedigini gosteren tur), %.3f s, tur basina %.2f ms\n",
         BITTI == 1 ? "durdu" : "DURMADI (azami tur)", TUR, t2 - t1, (t2 - t1) * 1e3 / TUR);
  printf("hiz          %.3g transistor-serit guncellemesi / s; yukleme %.3f s\n", (double)(N - NIN) * L * TUR / (t2 - t1), t1 - t0);
  printf("cikis ozeti  %016llx\n", (unsigned long long)h);
  if (NOUT * L <= 1024) for (uint32_t o = 0; o < NOUT; o++) {
    printf("cikis %u (transistor %u): ", o, cikis_no(o));
    for (uint32_t l = 0; l < (GEC ? GEC : L); l++) { putchar('0' + (int)BIT(cikis_no(o), l)); } putchar('\n');
  }
  if (by) {
    uint8_t *bv = oku(by, &n); uint32_t bL, badet, bg; memcpy(&bL, bv + 8, 4); memcpy(&badet, bv + 12, 4); memcpy(&bg, bv + 16, 4);
    if (bL != L || badet != NOUT) { fprintf(stderr, "beklenen dosyasi uymuyor\n"); return 1; }
    uint64_t dogru = 0, yanlis = 0;
    for (uint32_t o = 0; o < NOUT; o++) for (uint32_t l = 0; l < bg; l++) {
      int e = bv[20 + (size_t)o * SB + l / 8] >> (l % 8) & 1;
      if ((int)BIT(cikis_no(o), l) == e) dogru++; else yanlis++;
    }
    printf("karsilastirma %llu / %llu cikis biti beklenenle ayni, %llu farkli\n",
           (unsigned long long)dogru, (unsigned long long)(dogru + yanlis), (unsigned long long)yanlis);
  }
  return 0;
}
