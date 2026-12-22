#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

void setup_gadget() {
    __asm__("pop %rdi; ret;");
}

void library_menu() {
    char mahasiswa_name[32];

    printf("\n============================================\n");
    printf("     Selamat datang di Perpustakaan Unej     \n");
    printf("==============================================\n");
    printf("1. Lihat Buku\n");
    printf("2. Absen\n");
    printf("Pilih opsi: ");

    int choice;
    if (scanf("%d", &choice) != 1) return;
    getchar(); // Clear newline

    if (choice == 1) {
        printf("\n[📜] Jurnal Keamanan siber\n");
        printf("[📜] Jurnal Machine Learning\n");
        printf("[📜] Skripi {jangan sentuh ini)\n");
    } else if (choice == 2) {
        printf("\nMasukkan nama kamu: ");
        read(0, mahasiswa_name, 128);
        printf("Mahasiswa '%s' berhasil diabsen!\n", mahasiswa_name);
    } else {
        printf("\n[X] Opsi tidak valid!\n");
    }
}

int main() {
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stdin, NULL, _IONBF, 0);

    while(1) {
        library_menu();
    }
    return 0;
}
