#!/usr/bin/env python3
import sys
import time
import re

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
    
    ans = sys.stdin.readline().strip().lower()
    
    # Hapus tanda baca dan ganti spasi/strip dengan underscore
    ans = re.sub(r'[^\w\s]', '', ans)
    ans = ans.replace(" ", "_").replace("-", "_")
    
    if ans in expected_answers:
        print("[+] Benar!")
        return True
    else:
        print("[-] Salah. Sesi diakhiri.")
        return False

def main():
    print_slow("======================================================")
    print_slow("        Napak Tilas Sang Elang - The Dandelion        ")
    print_slow("======================================================")
    print_slow("Aku sangat suka lore di genshin, sehingga aku memutuskan untuk menuju ke sebuah tempat di monstad tempat banyak sekali rak buku berjejeran. Di dalamnya aku menemui banyak buku menarik dan...orang yang menarik (?), namanya adalah ela musk.")
    print_slow("")
    print_slow("Notes:")
    print_slow(" - Format jawaban gunakan huruf kecil (lowercase).")
    print_slow(" - Spasi diganti dengan underscore (contoh: wind_rise).")
    print_slow(" - Abaikan tanda baca (koma/titik) pada jawaban kalimat panjang.")
    print_slow(" - Satu jawaban salah, sesi akan langsung diputus.")

    print_slow("\n[Image 1]")
    if not ask("[1/8] Apa nama tempatku berada di lokasi ini?", ["perpustakaan_knights_of_favonius", "knights_of_favonius_library", "favonius_library"]): return
    
    print_slow("\nDi seberang perpustakaan knight of favonius, aku masuk ke sebuah ruangan milih grand master jean. Didalam ruangan tersebut, aku menemukan sebuah buku yang menarik. Buku yang berkisah tentang seorang yang awalnya budak, sang pendiri Knights of Favonius, Seorang gadis berambut merah membara. Melihat wataknya aku ingin membaca buku ini lebih jauh dan mempelajari kisah tentang dia.")
    if not ask("[2/8] Apa nama buku yang dimaksud?", ["the_legend_of_vennessa", "legenda_vennessa", "legend_of_vennessa"]): return
    
    print_slow("\nLegenda Vennessa.")
    print_slow("\"Seorang gadis berambut merah membara.\"")
    print_slow("\"Yang berasal dari alam liar di Selatan\"")
    print_slow("\"Lahir dalam kebebasan, namun sekarang dalam kekangan\"")
    if not ask("[3/8] Apa nama tempat yang dimaksud alam liar di Selatan?", ["southern_plains", "padang_rumput_selatan"]): return

    print_slow("\n[Image 2]")
    print_slow("Setelah membaca buku ini, aku berangkat pergi ke sebuah tempat yang damai di monstad. Tempat ini..ntah kenapa terasa sangat nyaman. Aku berada di depan patung barbatos dengan pohon oak raksasa tumbuh dibelakangnya.")
    if not ask("[4/8] Apa nama tempatku saat ini berada?", ["windrise", "wind_rise"]): return
    
    print_slow("\nSaat pagi dan siang hari di Wind Rise, kamu bisa menemukan seorang peneliti. Peneliti ini mempunyai hubungan dengan ela musk.")
    if not ask("[5/8] Siapa orang yang dimaksud?", ["dr_edith", "edith", "dr_edith"]): return

    print_slow("\nDia adalah Dr.Edith, adik ela musk. Aku kaget, kukira dia adalah kakanya. Dari dia, aku tau kalau pohon ini memiliki sejarah dan hubungan dengan vennessa. Beberapa tahun kemudian, setelah pemulihan dari Mondstadt, Vennessa naik ke Celestia dengan wujud burung elang. Vennessa tetap mengawasi Mondstadt selama bertahun-tahun. Pada tempat dimana dia naik ke Celestia, sebuah pohon ini tumbuh. Bayangan dari pohon tersebut melindungi Statue of The Seven yang dibuat di kaki pohon tersebut dari hujan dan angin seperti saat Vennessa melindungi Mondstadt. Pohon oak tersebut memiliki hubungan khusus dengan elemen Anemo dan juga pada Archon Anemo. Ketika Barbatos terluka setelah kehilangan Gnosisnya, dia dapat sembuh dengan berada di dekat Simbol dari Pahlawan Mondstadt.")
    print_slow("Aku teringat sebuah syair:")
    print_slow("Di sepanjang jalan Mondstadt aku berjalan.")
    print_slow("Udara dipenuhi dengan bau kesengsaraan dan dengung sorak-sorai.")
    print_slow("Aku melihat bangsawan yang paling arogan.")
    print_slow("Aku melihat yang paling menyedihkan dari yang miskin.")
    if not ask("[6/8] Apa nama buku dari cuplikan syair yang disebutkan?", ["syair_prajurit", "syair_prajurit_i", "ballads_of_the_squire", "ballads_of_the_squire_i"]): return

    print_slow("\n[Image 3]")
    print_slow("Aku memutuskan untuk pergi ke timur laut monstad. Tempat dimana sejarah awal sekaligus kelam pernah terjadi. Tempat dimana vennessa mendapat julukan \"Lionfang Knight\". Di dekat sana ada sebuah sundial (jam matahari) kuno. Ada sebuah interaksi menarik yang bisa kita lakukan.")
    if not ask("[7/8] Apa bunyi tulisan yang terukir di sundial? (Bahasa Inggris)", ["seeds_of_stories_brought_by_the_wind_and_cultivated_by_time"]): return

    print_slow("\n[Image 4]")
    print_slow("Akhirnya, aku sampai di tempat terakhir singgahku. Di era kuno tempat ini awalnya dibangun oleh masyarakat Arcadia untuk memuja Istaroth, sang Penguasa Waktu. Di sini, roh angin bernama Barbatos (Venti) bertemu Istaroth dan menerima sebagian kekuatannya. Setelah kejayaan Arcadia runtuh, kuil ini beralih fungsi menjadi arena gladiator. Para bangsawan korup pada masa itu memaksa para budak untuk bertarung sampai mati demi hiburan mereka.")
    if not ask("[8/8] Apa nama tempat yang dimaksud?", ["thousand_winds_temple", "kuil_seribu_angin"]): return

    print_slow("\nHubungan antara Vennessa dan Thousand Winds Temple bersifat langsung dan tragis. Vennessa, yang saat itu merupakan seorang budak dari kaum Muratan, dipaksa menjadi gladiator dan bertarung di arena yang terletak di dalam kompleks Thousand Winds Temple. Dari belenggu di Thousand Winds Temple, hingga sayap yang membentang di atas Windrise, perjalanan Vennessa adalah tentang menemukan kebebasan, lalu menggunakannya untuk melindungi orang lain. Di bawah pohon ini, kisahnya tidak berakhir; ia hanya berubah bentuk, menjadi angin yang selalu menjaga Mondstadt.")
    print_slow("\n[!] Penelusuran lore berhasil diselesaikan!")
    print_slow("[!] Flag: LA26{if_you_find_this_website:https://wiki.hoyolab.com/pc/genshin/entry/4901#1_then_you_find_everything_about_her}\n")

if __name__ == "__main__":
    main()
