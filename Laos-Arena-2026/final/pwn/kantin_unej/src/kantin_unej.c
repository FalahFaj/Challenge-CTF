/* ============================================================================
 *  KANTIN UNEJ v2.0 (beta)                                        [ HARD #1 ]
 * ----------------------------------------------------------------------------
 *  Kategori : Pwn / Heap
 *  Mitigasi : Non-PIE, NX, Full RELRO, TANPA Canary
 *  Bug      : Use-After-Free (read + write) + Double-Free (pointer tidak
 *             di-NULL setelah free)  ->  tcache poisoning (glibc 2.39,
 *             harus nge-bypass SAFE-LINKING).
 *  Tujuan   : Timpa pointer fungsi global `promo_handler` supaya menu
 *             "Promo hari ini" manggil `win()` -> print flag.
 * ============================================================================ */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

#define MAX_MENU 8

/* Global function pointer yang dipanggil oleh menu "Promo hari ini".
 * Dipaksa 16-byte aligned biar lolos cek `aligned_OK()` punya tcache. */
void (*promo_handler)(void) __attribute__((aligned(16))) = NULL;

static void no_promo(void) {
    puts("[promo] Hmm, hari ini belum ada promo :(");
}

static void win(void) {
    char flag[128];
    FILE *f = fopen("flag.txt", "r");
    if (f == NULL) {
        puts("[!] flag.txt ga ada, lapor atmint ya.");
        exit(1);
    }
    fgets(flag, sizeof(flag), f);
    printf("\n  [+] BOOM! Sistem Kantin UNEJ berhasil dibobol!\n");
    printf("  [+] Kamu dapet voucher makan gratis:\n  %s\n", flag);
    fflush(stdout);
}

struct Menu {
    char nama[32];
};

static struct Menu *daftar_menu[MAX_MENU];
static size_t       ukuran[MAX_MENU];

static int baca_int(void) {
    int x;
    if (scanf("%d", &x) != 1) exit(0);
    getchar(); /* buang newline */
    return x;
}

static void tampil_menu(void) {
    puts("\n============ KANTIN UNEJ ============");
    puts(" 1. Tambah menu");
    puts(" 2. Ubah menu");
    puts(" 3. Hapus menu");
    puts(" 4. Lihat menu");
    puts(" 5. Promo hari ini");
    puts(" 6. Keluar");
    puts("=====================================");
    printf("Pilih: ");
}

static void tambah(void) {
    printf("Index (0-%d): ", MAX_MENU - 1);
    int idx = baca_int();
    if (idx < 0 || idx >= MAX_MENU) { puts("[x] index invalid"); return; }
    if (daftar_menu[idx] != NULL)   { puts("[x] slot sudah terisi"); return; }

    printf("Ukuran nama menu: ");
    int sz = baca_int();
    if (sz < 16 || sz > 0x200) { puts("[x] ukuran harus 16-512"); return; }

    daftar_menu[idx] = malloc(sz);
    if (daftar_menu[idx] == NULL) { puts("[x] malloc gagal"); return; }
    ukuran[idx] = sz;

    printf("Nama menu: ");
    char *nama = (char *)daftar_menu[idx];
    int n = read(0, nama, sz);
    if (n > 0 && nama[n - 1] == '\n') nama[n - 1] = '\0';
    puts("[+] menu ditambahkan");
}

static void ubah(void) {
    printf("Index (0-%d): ", MAX_MENU - 1);
    int idx = baca_int();
    if (idx < 0 || idx >= MAX_MENU || daftar_menu[idx] == NULL) { puts("[x] invalid"); return; }

    printf("Nama menu baru: ");
    read(0, daftar_menu[idx], ukuran[idx]);   /* VULN: UAF write kalau udah di-free */
    puts("[+] menu diubah");
}

static void hapus(void) {
    printf("Index (0-%d): ", MAX_MENU - 1);
    int idx = baca_int();
    if (idx < 0 || idx >= MAX_MENU || daftar_menu[idx] == NULL) { puts("[x] invalid"); return; }

    free(daftar_menu[idx]);                   /* VULN: pointer TIDAK di-NULL -> double free + UAF */
    puts("[+] menu dihapus");
}

static void lihat(void) {
    printf("Index (0-%d): ", MAX_MENU - 1);
    int idx = baca_int();
    if (idx < 0 || idx >= MAX_MENU || daftar_menu[idx] == NULL) { puts("[x] invalid"); return; }

    printf("Menu: ");
    write(1, daftar_menu[idx], ukuran[idx]);  /* VULN: UAF read -> bocorin fd tcache (safe-link) */
    puts("");
}

static void promo(void) {
    if (promo_handler != NULL) promo_handler();
    else no_promo();
}

int main(void) {
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stdin,  NULL, _IONBF, 0);

    puts("Selamat datang di sistem Kantin UNEJ v2.0 (beta)!");
    puts("Fitur 'promo' masih eksperimental, ati-ati ya.");

    for (;;) {
        tampil_menu();
        int c = baca_int();
        switch (c) {
            case 1: tambah(); break;
            case 2: ubah();   break;
            case 3: hapus();  break;
            case 4: lihat();  break;
            case 5: promo();  break;
            case 6: puts("Dadah~"); exit(0);
            default: puts("[x] pilihan invalid"); break;
        }
    }
    return 0;
}
