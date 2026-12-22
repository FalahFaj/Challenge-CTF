#!/usr/bin/env python3
import sys
import time

def print_slow(text):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(0.01)
    print()

def ask(question, expected_answers):
    print("\n" + question)
    sys.stdout.write("> ")
    sys.stdout.flush()
    
    ans = sys.stdin.readline().strip().lower().replace(" ", "_").replace("-", "_")
    
    if ans in expected_answers:
        print("[+] Benar!")
        return True
    else:
        print("[-] Salah. Sesi diakhiri.")
        return False

def main():
    print_slow("======================================================")
    print_slow("          Halu Trip - Retrace The Journey             ")
    print_slow("======================================================")
    print_slow("Kemarin aku sempet nonton debut vtuber baru dari asobi mawaritai, dari situ aku kepikiran untuk melakukan trip ke jepang!")
    print_slow("")
    print_slow("Notes:")
    print_slow(" - Format jawaban gunakan huruf kecil (lowercase).")
    print_slow(" - Spasi diganti dengan underscore (contoh: tokyo_tower).")
    print_slow(" - Satu jawaban salah, sesi akan langsung diputus.")

    # Foto/Video 1 (Mita Station)
    if not ask("[1/6] Petunjuk 1: Aku tiba di sebuah stasiun kereta bawah tanah. Apa nama stasiun tempatku berada?", ["mita", "mita_station", "stasiun_mita", "mita_sta"]): return
    if not ask("[2/6] Petunjuk 1: Berdasarkan jadwal Asakusa Line di stasiun tersebut, apa jenis layanan kereta tujuan Haneda Airport yang berangkat pada pukul 05:22?", ["rapid_limited_express", "rapid_limited", "rapid_express"]): return
    
    # Foto 2 (Keio Nakadori)
    if not ask("[3/6] Petunjuk 2: Setelah keluar stasiun, aku menyusuri sebuah jalan/gang perbelanjaan yang ramai, tempatnya juga banyak banget kedai dan restorannya. Apa nama jalan/tempat tersebut?", ["keio_nakadori", "keio_nakadori_shopping_street", "keio_naka_dori"]): return
    if not ask("[4/6] Petunjuk 2: Di jalan tersebut, aku mampir di kedai pinggir jalan untuk mengganjal perut dengan membeli onigiri. Apa nama kedai tersebut?", ["nigirimeshi", "nigirimeshi_tamachi", "nigirimeshi_mita"]): return
    
    # Foto 3 (Cover Corp)
    if not ask("[5/6] Petunjuk 3: Di perhentian terakhir, aku memotret pemandangan di seberang gedung utamaku. Apa nama jalan raya utama tempat gedung (targetku) itu berada?", ["daiichikeihin", "daiichikeihin_ave", "dai_ichi_keihin", "dai_ichi_keihin_ave", "route_15", "national_route_15"]): return
    if not ask("[6/6] Petunjuk 3: Pertanyaan terakhir: Instansi atau perusahaan apa yang sebenarnya menjadi tujuan utamaku (gedung instansi oshi ku...)?", ["cover_corp", "cover_corporation", "hololive", "hololive_production", "cover"]): return

    print_slow("\n[!] Jadi ini ya kantor instansi oshi ku.")
    print_slow("[!] Flag: LA26{jangan_lupa_nonton_debut_my_kisah:https://www.youtube.com/@SorashinaSopia}\n")

if __name__ == "__main__":
    main()
