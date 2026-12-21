/* BAGLANTI skillpack: sanal transistorler arasindaki tellerin tablosu.
 * Transistor durumuna dokunmaz; yalnizca baglanti tablosunu (ve sinama girdilerini) uretir.
 *
 *   bag cevir <devre.bag> <devre.bin> [kopya]          yazili devreyi kalip olarak tabloya cevir, kopya kez klonlanir
 *   bag tablo <tablo.txt> <girdi.bin> <beklenen.bin>   "010110 1" satirlarindan serit girdisi/beklenen
 *   bag toplayici <w> <kopya> <serit> <tohum> <devre.bin> <girdi.bin> <beklenen.bin>
 *        kopya tane w bitlik elde-yayan toplayici, yalniz NAND; her seritte ayri a,b,elde.
 *        kopya=1 ve serit=2^(2w+1) ise seritler butun girdileri sirayla dener.
 *   bag toplayici-tablo <w> <p> <kopya> <serit> <tohum> <devre.bin> <girdi.bin> <beklenen.bin>
 *        ayni toplayici, ama p bitlik parcalar halinde: her parca (p+1) TABLO HUCRESI, her hucrenin
 *        2p+1 teli ve 2^(2p+1) bitlik tablosu var. Tablolar bir kez yazilir, butun parcalar ve kopyalar paylasir.
 *        Giris ve cikis sirasi NAND toplayiciyla ayni; girdi.bin / beklenen.bin bayt bayt ayni cikar.
 *
 * devre.bin (KALIP): "SBAG2\0\0\0", u32 M, u32 giris, u32 cikis, u32 kopya, u8 tablo[M], u32 a[M], u32 b[M], u32 cikis_no[cikis]
 *   Tel tablosu bir kalibin (M transistor) tellerini tutar, numaralar kalibin icindedir (0..M-1).
 *   Kopya k'nin transistoru j, k*M+j'dir; teli a[j] -> k*M+a[j]. Kalibin 0..giris-1'i giristir.
 *   Butun devre: kopya*M transistor; giris sirasi kopya*giris, cikis sirasi kopya*cikis (kopya kopya).
 *   tablo: 4 hucre, bit (2*y+x) = f(x=a, y=b).
 * TABLO HUCRESI varsa baslik "SBAG3" olur ve cikis_no'dan sonra gelir:
 *   u32 hucre_sayisi, her biri icin: u32 k, u32 tablo_no, u32 tel[k]  (tel numaralari kalip icinde)
 *   u32 tablo_sayisi, her biri icin: u32 k, 2^k/8 bayt (bit idx = sum tel[m]'nin degeri << m)
 *   Tablo hucresinin kendi satirinda tablo = 0xF0, a = hucre numarasi, b = 0.
 * girdi.bin / beklenen.bin: "SSER1\0\0\0", u32 serit, u32 adet, u32 gecerli_serit, sonra her biri icin serit/8 bayt (serit=1 ise 1 bayt).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

typedef struct { uint32_t n, nin, nout, cap, kopya; uint8_t *t; uint32_t *a, *b, *out;
  uint32_t nh, hk[256], hno[256], htel[256][24]; uint32_t nt, tk[16]; uint8_t *tbit[16]; } Devre;

static void yer(Devre *d, uint32_t n) {
  if (n <= d->cap) return; d->cap = n * 2 + 64;
  d->t = realloc(d->t, d->cap); d->a = realloc(d->a, d->cap * 4); d->b = realloc(d->b, d->cap * 4);
  if (!d->t || !d->a || !d->b) { fprintf(stderr, "bellek yok\n"); exit(1); }
}
static uint32_t ekle(Devre *d, uint8_t t, uint32_t a, uint32_t b) {
  yer(d, d->n + 1); d->t[d->n] = t; d->a[d->n] = a; d->b[d->n] = b; return d->n++;
}
#define NAND 0x7 /* 1,1,1,0 */
static uint8_t tur(const char *s) {
  if (!strcmp(s, "NAND")) return 0x7; if (!strcmp(s, "AND")) return 0x8; if (!strcmp(s, "OR")) return 0xE;
  if (!strcmp(s, "NOR")) return 0x1; if (!strcmp(s, "XOR")) return 0x6; if (!strcmp(s, "XNOR")) return 0x9;
  if (!strcmp(s, "NOT")) return 0x1; if (!strcmp(s, "BUF")) return 0x8;
  if (!strncmp(s, "LUT", 3)) return (uint8_t)strtoul(s + 3, 0, 16) & 0xF;
  fprintf(stderr, "bilinmeyen tur: %s\n", s); exit(1);
}
static void yaz_devre(const Devre *d, const char *yol) {
  FILE *f = fopen(yol, "wb"); if (!f) { perror(yol); exit(1); }
  fwrite(d->nh ? "SBAG3\0\0\0" : "SBAG2\0\0\0", 1, 8, f); fwrite(&d->n, 4, 1, f); fwrite(&d->nin, 4, 1, f); fwrite(&d->nout, 4, 1, f); fwrite(&d->kopya, 4, 1, f);
  fwrite(d->t, 1, d->n, f); fwrite(d->a, 4, d->n, f); fwrite(d->b, 4, d->n, f); fwrite(d->out, 4, d->nout, f);
  if (d->nh) {
    fwrite(&d->nh, 4, 1, f);
    for (uint32_t h = 0; h < d->nh; h++) { fwrite(&d->hk[h], 4, 1, f); fwrite(&d->hno[h], 4, 1, f); fwrite(d->htel[h], 4, d->hk[h], f); }
    fwrite(&d->nt, 4, 1, f);
    for (uint32_t t = 0; t < d->nt; t++) { fwrite(&d->tk[t], 4, 1, f); fwrite(d->tbit[t], 1, ((size_t)1 << d->tk[t]) / 8, f); }
  }
  fclose(f);
}
static void yaz_serit(const char *yol, uint32_t L, uint32_t adet, uint32_t gecerli, const uint8_t *v) {
  FILE *f = fopen(yol, "wb"); if (!f) { perror(yol); exit(1); }
  uint32_t B = L == 1 ? 1 : L / 8;
  fwrite("SSER1\0\0\0", 1, 8, f); fwrite(&L, 4, 1, f); fwrite(&adet, 4, 1, f); fwrite(&gecerli, 4, 1, f); fwrite(v, 1, (size_t)adet * B, f); fclose(f);
}

static int cevir(const char *giris, const char *cikis, uint32_t kopya) {
  FILE *f = fopen(giris, "r"); if (!f) { perror(giris); return 1; }
  Devre d = {0}; char sat[512], k[64], t[64]; long x, y; int nout = 0; uint32_t outs[4096];
  while (fgets(sat, sizeof sat, f)) {
    char *c = strchr(sat, '#'); if (c) *c = 0;
    if (sscanf(sat, "%63s", k) != 1) continue;
    if (!strcmp(k, "giris")) { sscanf(sat, "%*s %ld", &x); for (long i = 0; i < x; i++) ekle(&d, 0, 0, 0); d.nin = x; }
    else if (!strcmp(k, "t")) {
      int m = sscanf(sat, "%*s %63s %ld %ld", t, &x, &y); if (m == 2) y = x;
      if (x >= d.n || y >= d.n) { fprintf(stderr, "tel ileri numaraya gidiyor: %s", sat); }
      ekle(&d, tur(t), x, y);
    } else if (!strcmp(k, "cikis")) {
      char *p = sat + 5; int o; while (sscanf(p, "%ld%n", &x, &o) == 1) { outs[nout++] = x; p += o; }
    }
  }
  fclose(f); d.nout = nout; d.out = outs; d.kopya = kopya; yaz_devre(&d, cikis);
  printf("cevrildi: kalip %u transistor (%u giris), %u cikis, %u kopya -> %s\n", d.n, d.nin, d.nout, kopya, cikis); return 0;
}

static int tablo(const char *yol, const char *gyol, const char *byol) {
  FILE *f = fopen(yol, "r"); if (!f) { perror(yol); return 1; }
  char bit[128], cik[128]; int satir = 0, nin = 0, nout = 0; static char G[4096][64], C[4096][64];
  while (fscanf(f, "%127s %127s", bit, cik) == 2 && satir < 4096) {
    nin = strlen(bit); nout = strlen(cik); memcpy(G[satir], bit, nin); memcpy(C[satir], cik, nout); satir++;
  }
  fclose(f);
  uint32_t L = 64; while (L < (uint32_t)satir) L *= 2;
  uint8_t *gv = calloc((size_t)nin * L / 8, 1), *bv = calloc((size_t)nout * L / 8, 1);
  for (int s = 0; s < satir; s++) {
    for (int i = 0; i < nin; i++) if (G[s][i] == '1') gv[(size_t)i * L / 8 + s / 8] |= 1 << (s % 8);
    for (int o = 0; o < nout; o++) if (C[s][o] == '1') bv[(size_t)o * L / 8 + s / 8] |= 1 << (s % 8);
  }
  yaz_serit(gyol, L, nin, satir, gv); yaz_serit(byol, L, nout, satir, bv);
  printf("tablo: %d satir, %d giris, %d cikis, %u serit (bos seritler: %u)\n", satir, nin, nout, L, L - satir);
  return 0;
}

static uint64_t xs(uint64_t *s) { *s ^= *s << 13; *s ^= *s >> 7; *s ^= *s << 17; return *s; }

static int toplayici(int w, int p, uint32_t kopya, uint32_t L, uint64_t tohum, const char *dy, const char *gy, const char *by) {
  Devre d = {0}; uint32_t gk = 2 * w + 1, ck = w + 1;      /* tek kalip: bir toplayici */
  d.nin = gk; d.kopya = kopya;
  for (uint32_t i = 0; i < gk; i++) ekle(&d, 0, 0, 0);      /* girisler: a0..a(w-1), b0..b(w-1), elde */
  d.nout = ck; d.out = malloc((size_t)ck * 4);
  if (p) {                                                  /* tablo parcalari */
    uint32_t k = 2 * p + 1; size_t sat = (size_t)1 << k;
    if (w % p || k > 24 || w / p * (p + 1) > 256) { fprintf(stderr, "parca uymuyor\n"); exit(1); }
    d.nt = p + 1;                                           /* tablo o: (a+b+elde) >> o, o = 0..p */
    for (int o = 0; o <= p; o++) {
      d.tk[o] = k; d.tbit[o] = calloc(sat / 8, 1);
      for (size_t x = 0; x < sat; x++) {
        uint64_t a = x & ((1u << p) - 1), b = (x >> p) & ((1u << p) - 1), ci = x >> (2 * p);
        if ((a + b + ci) >> o & 1) d.tbit[o][x / 8] |= 1 << (x % 8);
      }
    }
    uint32_t c = 2 * w;
    for (int q = 0; q < w / p; q++) {
      uint32_t hn[64];
      for (int o = 0; o <= p; o++) {
        uint32_t h = d.nh++; d.hk[h] = k; d.hno[h] = o;
        for (int m = 0; m < p; m++) { d.htel[h][m] = q * p + m; d.htel[h][p + m] = w + q * p + m; }
        d.htel[h][2 * p] = c; hn[o] = ekle(&d, 0xF0, h, 0);
      }
      for (int o = 0; o < p; o++) d.out[q * p + o] = hn[o];
      c = hn[p];
    }
    d.out[w] = c;
  } else
  { uint32_t Bb = w, c = 2 * w;
    for (int i = 0; i < w; i++) {
      uint32_t a = i, b = Bb + i;
      uint32_t n1 = ekle(&d, NAND, a, b), n2 = ekle(&d, NAND, a, n1), n3 = ekle(&d, NAND, b, n1);
      uint32_t s1 = ekle(&d, NAND, n2, n3), n4 = ekle(&d, NAND, s1, c), n5 = ekle(&d, NAND, s1, n4);
      uint32_t n6 = ekle(&d, NAND, c, n4), top = ekle(&d, NAND, n5, n6), co = ekle(&d, NAND, n4, n1);
      d.out[i] = top; c = co;
    }
    d.out[w] = c;
  }
  yaz_devre(&d, dy);
  uint32_t B = L == 1 ? 1 : L / 8;
  uint32_t nin = gk * kopya, nout = ck * kopya;
  uint8_t *gv = calloc((size_t)nin * B, 1), *bv = calloc((size_t)nout * B, 1);
  int tam = (kopya == 1 && L == (1u << gk)); uint64_t s = tohum ? tohum : 88172645463325252ULL;
  uint64_t m = w == 64 ? ~0ULL : (1ULL << w) - 1;
  for (uint32_t k = 0; k < kopya; k++)
    for (uint32_t l = 0; l < L; l++) {
      uint64_t a, b, ci;
      if (tam) { a = l & m; b = (l >> w) & m; ci = (l >> (2 * w)) & 1; }
      else { a = xs(&s) & m; b = xs(&s) & m; ci = xs(&s) & 1; }
      unsigned __int128 t = (unsigned __int128)a + b + ci;
      for (int i = 0; i < w; i++) {
        if (a >> i & 1) gv[(size_t)(k * gk + i) * B + l / 8] |= 1 << (l % 8);
        if (b >> i & 1) gv[(size_t)(k * gk + w + i) * B + l / 8] |= 1 << (l % 8);
      }
      if (ci) gv[(size_t)(k * gk + 2 * w) * B + l / 8] |= 1 << (l % 8);
      for (int i = 0; i <= w; i++) if ((uint64_t)(t >> i) & 1) bv[(size_t)(k * ck + i) * B + l / 8] |= 1 << (l % 8);
    }
  yaz_serit(gy, L, nin, L, gv); yaz_serit(by, L, nout, L, bv);
  size_t tb = 0; for (uint32_t t = 0; t < d.nt; t++) tb += ((size_t)1 << d.tk[t]) / 8;
  if (p) printf("toplayici-tablo: %d bitlik %d parca, parca basina %d tablo hucresi (%d tel), %u ayri tablo, toplam %zu bayt\n",
                p, w / p, p + 1, 2 * p + 1, d.nt, tb);
  printf("toplayici: kalip %u transistor (%u giris, %u %s), %u kopya = %llu transistor, %u cikis, %u serit%s\n",
         d.n, gk, d.n - gk, p ? "tablo hucresi" : "NAND", kopya, (unsigned long long)d.n * kopya, nout, L, tam ? " (butun girdiler)" : "");
  return 0;
}

int main(int c, char **v) {
  if ((c == 4 || c == 5) && !strcmp(v[1], "cevir")) return cevir(v[2], v[3], c == 5 ? strtoul(v[4], 0, 10) : 1);
  if (c == 5 && !strcmp(v[1], "tablo")) return tablo(v[2], v[3], v[4]);
  if (c == 9 && !strcmp(v[1], "toplayici"))
    return toplayici(atoi(v[2]), 0, strtoul(v[3], 0, 10), strtoul(v[4], 0, 10), strtoull(v[5], 0, 10), v[6], v[7], v[8]);
  if (c == 10 && !strcmp(v[1], "toplayici-tablo"))
    return toplayici(atoi(v[2]), atoi(v[3]), strtoul(v[4], 0, 10), strtoul(v[5], 0, 10), strtoull(v[6], 0, 10), v[7], v[8], v[9]);
  fprintf(stderr, "kullanim: bag cevir|tablo|toplayici|toplayici-tablo ... (dosyanin basina bak)\n"); return 1;
}
