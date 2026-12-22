#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

void ignite_portal() {
    char flag[64];
    FILE *f = fopen("flag.txt", "r");
    if (f == NULL) {
        printf("Error: Silahkan lapor atmint\n");
        exit(1);
    }
    fgets(flag, sizeof(flag), f);
    printf("\nWHOOSH! Portal Nether got ignited\n");
    printf("Dimensions Unlocked: %s\n", flag);
    fclose(f);
}

void build_portal() {
    char portal_name[32];
    
    printf("=========================================\n");
    printf("   MINECRAFT PORTAL DIMENSION   \n");
    printf("=========================================\n");
    printf("Masukkan nama/deskripsi portal kamu: ");
    
    // Vulnerability: Buffer 32 byte, tapi dibaca 128 byte
    read(0, portal_name, 128); 
    
    printf("\nMembangun struktur portal '%s'...\n", portal_name);
    printf("Menyalakan Flint and Steel...\n");
    printf("wait... HOW TO IGNITE THIS PORTAL?\n");
}

int main() {
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stdin, NULL, _IONBF, 0);
    
    build_portal();
    return 0;
}
