#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <inttypes.h>
#include "kok_beceri.h"
/* kok_beceri oku            : stdin "is a b" -> satir satir sonuc (Python ile karsilastirma)
   kok_beceri ozet N [boz]   : girdi_uret(0..N-1) ozeti */
int main(int argc, char **argv) {
    if (argc >= 2 && !strcmp(argv[1], "oku")) {
        int is; uint64_t a, b;
        while (scanf("%d %" SCNu64 " %" SCNu64, &is, &a, &b) == 3) {
            Sonuc s = kok_beceri(is, a, b, 0);
            printf("%u", s.durum);
            if (s.durum == TURETILDI) {
                if (is == IS_BOLME) printf(" %" PRIu64 " %" PRIu64, s.c[0], s.c[1]);
                else if (is == IS_EBOB) printf(" %" PRIu64 " %" PRId64 " %" PRId64, s.c[0], (int64_t)s.c[1], (int64_t)s.c[2]);
                else for (uint32_t i = 0; i < s.adet; i++) printf(" %u", s.carpan[i]);
            }
            printf("\n");
        }
        return 0;
    }
    uint64_t n = argc >= 3 ? strtoull(argv[2], 0, 10) : 1000000, say[3][3] = {{0}}, karma = 0;
    int boz = argc >= 4 ? atoi(argv[3]) : 0;
    for (uint64_t i = 0; i < n; i++) {
        int is; uint64_t a, b; girdi_uret(i, &is, &a, &b);
        Sonuc s = kok_beceri(is, a, b, boz);
        say[is][s.durum]++; karma = ozet_kat(karma, i, &s);
    }
    const char *ad[3] = {"bolme", "ebob", "carpan"};
    printf("{\"n\": %" PRIu64 ", \"boz\": %d", n, boz);
    for (int k = 0; k < 3; k++)
        printf(", \"%s\": {\"turetildi\": %" PRIu64 ", \"antinomi\": %" PRIu64 ", \"kapsam_disi\": %" PRIu64 "}", ad[k], say[k][0], say[k][1], say[k][2]);
    printf(", \"karma\": \"%016" PRIx64 "\"}\n", karma);
    return 0;
}
