#include <stdio.h>
#include <stdlib.h>
#include <string.h>

struct Player {
    char name[32];
    int hp;
    int atk;
};

struct Boss {
    int hp;
    int atk;
    char name[16];
};

void win() {
    char flag[64];
    FILE *f = fopen("flag.txt", "r");
    
    if (f == NULL) {
        printf("silahkan lapor atmint kalo flagnya gaada.\n");
        exit(1);
    }

    fgets(flag, sizeof(flag), f);
    printf("\nYou got a Chest: \n%s\n", flag);
    printf("\nSelamat! kamu dapet 10 primo dari mihoyo!\n");
}

void game() {
    struct Boss boss = {999999, 9999, "Ronova"};
    struct Player player = {"Rafky", 100, 10};
    
    int choice;
    
    printf("=== WELCOME TO PWN RPG ===\n");
    
    while(1) {
        if (player.atk != 10) {
            printf("\n[🚨] MIHOYO ANTI-CHEAT DETECTED!!\n");
            printf("Lain kali kalo nimpa dipikir mas\n");
            exit(1);
        }
        printf("\n--- STATUS ---\n");
        printf("Player: %s | HP: %d | ATK: %d\n", player.name, player.hp, player.atk);
        printf("Boss  : %s | HP: %d | ATK: %d\n", boss.name, boss.hp, boss.atk);
        printf("--------------\n");
        printf("1. Serang Boss\n");
        printf("2. Ganti Nama Player\n");
        printf("3. Menyerah\n");
        printf("Pilih aksi (1-3): ");
        
        if (scanf("%d", &choice) != 1) break;
        getchar(); // clear newline

        if (choice == 1) {
            boss.hp -= player.atk;
            printf("\n[>] Kamu menyerang %s sebesar %d damage!\n", boss.name, player.atk);
            
            if (boss.hp <= 0) {
                printf("\n[!] Boss tumbang!\n");
                win();
                return;
            }
            
            player.hp -= boss.atk;
            printf("[!] %s menyerang balik sebesar %d damage!\n", boss.name, boss.atk);
            
            if (player.hp <= 0) {
                printf("\n[X] Kamu mati! Game Over.\n");
                exit(0);
            }
        } 
        else if (choice == 2) {
            printf("Masukkan nama baru: ");
            // VULNERABILITY: Overread! Buffer name cuma 32, tapi dibaca 80 byte.
            // Player bisa overwrite struct 'boss' atau bahkan Return Address!
            read(0, player.name, 80); 
            printf("Nama berhasil diubah!\n");
        } 
        else {
            printf("Kamu kabur...\n");
            exit(0);
        }
    }
}

int main() {
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stdin, NULL, _IONBF, 0);
    game();
    return 0;
}
