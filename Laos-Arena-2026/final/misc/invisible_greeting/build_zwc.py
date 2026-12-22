# build_zwc.py
visible_text = "Selamat kepada finalis LAOS Arena 2026 here's the flag if you think you miss it and dont forget You're the greatest!!! keep fighting!!!"
flag = "LA26{i_just_dont_have_any_idea_lol_about_making_another_chall_so_i_hope_you_enjoy_it}"

# Kita pakai 2 karakter ZWC dasar biar "ga dukun"
ZERO = '\u200C' # Zero-Width Non-Joiner
ONE = '\u200D'  # Zero-Width Joiner

def encode_zwc(visible, secret):
    # 1. Ubah teks rahasia jadi biner (8-bit per karakter)
    binary_secret = ''.join(format(ord(c), '08b') for c in secret)
    
    # 2. Map '0' dan '1' ke karakter ZWC
    zwc_string = ''
    for bit in binary_secret:
        if bit == '0':
            zwc_string += ZERO
        else:
            zwc_string += ONE
            
    # 3. Selipkan ZWC tepat setelah kata "2026"
    insert_index = visible.find("2026") + 4
    
    return visible[:insert_index] + zwc_string + visible[insert_index:]

def decode_zwc(encoded_text):
    # Fungsi ini untuk ngetes aja apakah script kita berhasil
    extracted_binary = ''
    for char in encoded_text:
        if char == ZERO:
            extracted_binary += '0'
        elif char == ONE:
            extracted_binary += '1'
            
    # Pecah per 8 bit jadi huruf lagi
    chars = []
    for i in range(0, len(extracted_binary), 8):
        byte = extracted_binary[i:i+8]
        if len(byte) == 8:
            chars.append(chr(int(byte, 2)))
    return ''.join(chars)

# Eksekusi
hasil_encode = encode_zwc(visible_text, flag)

# Tulis ke file biar aman
with open("pesan_panitia.txt", "w", encoding="utf-8") as f:
    f.write(hasil_encode)

print("File pesan_panitia.txt berhasil dibuat!")
print("Sanity Check Decode:", decode_zwc(hasil_encode))
