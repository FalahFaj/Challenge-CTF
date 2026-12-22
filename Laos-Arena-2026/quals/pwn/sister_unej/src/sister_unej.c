#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

// Gadget helper biar ROP RDI gampang di biner

void setup_gadget() {
    __asm__("pop %rdi; ret;");
}

void krs_consultation() {
    char message[32];
    char revision_note[32];

    printf("\n================================================\n");
    printf("   SISTER UNEJ - PORTAL KONSULTASI DOSEN WALI   \n");
    printf("================================================\n");
    
    // VULNERABILITY 1: Format String Bug!
    printf("Kirim pesan singkat untuk Dosen Wali: ");
    read(0, message, 31);

    printf("[SISTER] Pesan terkirim: ");
    printf(message); // Bug: printf tanpa format specifier (%s)
    printf("\n");

    // VULNERABILITY 2: Buffer Overflow dengan Stack Canary Aktif!
    printf("\nInputkan data KRS: ");
    read(0, revision_note, 128); // Buffer 32 byte, dibaca 128 byte
    printf("[SISTER] Data KRS berhasil diperbarui!\n");
}

int main() {
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stdin, NULL, _IONBF, 0);

    krs_consultation();
    return 0;
}
