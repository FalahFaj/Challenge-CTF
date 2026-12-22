# Writeup - PWN RPG: Genshin Impwnctt

Bug: `read(0, player.name, 80)` menulis 80 byte ke buffer 32 byte, sehingga menimpa `hp`, `atk`, lalu struct `Boss` (HP boss jadi kecil). Set `atk` tetap `10` supaya lolos anti-cheat, lalu terus pilih *Serang Boss* sampai `boss.hp <= 0` → `win()`.
