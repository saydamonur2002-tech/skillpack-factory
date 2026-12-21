/* sor_en: stdin'den satir satir Ingilizce sual okur. Cikti: "K <ara bicim> = <sonuc>"  ya da  "B <neden>" */
#include <inttypes.h>
#include "dil_en.h"
int main(void) {
    char satir[4096];
    while (fgets(satir, sizeof satir, stdin)) {
        Deger d = oku_en(satir);
        if (d.hata) { printf("B %s%s%s\n", H_AD[d.hata], d.neden ? ": " : "", d.neden ? d.neden : ""); continue; }
        printf("K %s =", d.bicim);
        if (d.tur == V_INT) printf(" %" PRIu64, d.a);
        else if (d.tur == V_PAIR) printf(" %" PRIu64 " r %" PRIu64, d.a, d.b);
        else if (d.tur == V_BOOL) printf(" %s", d.a ? "yes" : "no");
        else for (uint32_t i = 0; i < d.n; i++) printf(" %u", d.f[i]);
        printf("\n");
    }
    return 0;
}
