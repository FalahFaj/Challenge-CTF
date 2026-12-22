/* ============================================================================
 *  REKTORAT UNEJ - Portal Pengangkatan Rektor                      [ HARD #2 ]
 * ----------------------------------------------------------------------------
 *  Kategori : Pwn / ROP (advanced)
 *  Mitigasi : PIE + Stack Canary + NX + FULL RELRO + SECCOMP (execve diblokir)
 *  Bug      : (1) Format String Bug  -> bocorin canary + base PIE + base libc
 *             (2) Buffer Overflow     -> kendali return address
 *  Tujuan   : execve() DIMATIKAN oleh seccomp, jadi system("/bin/sh") ga bisa.
 *             Harus ROP pakai gadget libc buat jalanin open/read/write (ORW)
 *             buat baca flag.txt langsung ke stdout.
 *
 *  Total 3 bocoran (canary, PIE, libc) + full ROP ORW = "hard banget".
 * ============================================================================ */

#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <string.h>
#include <stddef.h>
#include <sys/prctl.h>
#include <sys/syscall.h>
#include <linux/seccomp.h>
#include <linux/filter.h>
#include <linux/audit.h>

/* ---- Seccomp: cuma blokir execve & execveat, sisanya bebas ---- */
static void pasang_seccomp(void) {
    struct sock_filter filter[] = {
        BPF_STMT(BPF_LD | BPF_W | BPF_ABS, (offsetof(struct seccomp_data, arch))),
        BPF_JUMP(BPF_JMP | BPF_JEQ | BPF_K, AUDIT_ARCH_X86_64, 1, 0),
        BPF_STMT(BPF_RET | BPF_K, SECCOMP_RET_KILL_PROCESS),

        BPF_STMT(BPF_LD | BPF_W | BPF_ABS, (offsetof(struct seccomp_data, nr))),
        BPF_JUMP(BPF_JMP | BPF_JEQ | BPF_K, __NR_execve, 0, 1),
        BPF_STMT(BPF_RET | BPF_K, SECCOMP_RET_KILL_PROCESS),
        BPF_JUMP(BPF_JMP | BPF_JEQ | BPF_K, __NR_execveat, 0, 1),
        BPF_STMT(BPF_RET | BPF_K, SECCOMP_RET_KILL_PROCESS),

        BPF_STMT(BPF_RET | BPF_K, SECCOMP_RET_ALLOW),
    };
    struct sock_fprog prog = {
        .len    = (unsigned short)(sizeof(filter) / sizeof(filter[0])),
        .filter = filter,
    };
    prctl(PR_SET_NO_NEW_PRIVS, 1, 0, 0, 0);
    if (prctl(PR_SET_SECCOMP, SECCOMP_MODE_FILTER, &prog) != 0) {
        perror("prctl(seccomp)");
        exit(1);
    }
}

/* Fungsi yang isinya dirahasiakan (siluman, buat nyari-nyari di decompiler) */
static void debug_backdoor(void) {
    /* Bukan win, cuma jebakan :) */
    puts("[debug] fitur ini belum diimplementasi.");
}

static void proses_pengangkatan(void) {
    char catatan[64];

    puts("================================================");
    puts("   REKTORAT UNEJ  -  PORTAL PENGANGKATAN REKTOR  ");
    puts("================================================");

    printf("Nama calon rektor : ");
    read(0, catatan, 63);

    printf("[REKTORAT] Notulen diterima: ");
    printf(catatan);            /* <-- FORMAT STRING BUG */
    puts("");

    puts("");
    printf("Visi & Misi (maks 1024) : ");
    read(0, catatan, 0x400);    /* <-- BUFFER OVERFLOW */
    puts("[+] Dokumen pengangkatan berhasil diarsipkan.");
}

int main(void) {
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stdin,  NULL, _IONBF, 0);

    pasang_seccomp();
    proses_pengangkatan();
    return 0;
}
