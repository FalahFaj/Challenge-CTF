import os
from flask import Flask, render_template, request

app = Flask(__name__)

FLAG = os.environ.get("FLAG", "CTF{w4rmup_n3g4t1v3_1nd3x_byp4ss_m4st3r}")

BOOKS = {
    1: {
        "title": "Laskar Pelangi",
        "author": "Andrea Hirata",
        "year": 2005,
        "genre": "Drama / Inspiratif",
        "description": "Kisah tentang sepuluh anak dari keluarga miskin di Pulau Belitung yang berjuang menuntut ilmu."
    },
    2: {
        "title": "Bumi Manusia",
        "author": "Pramoedya Ananta Toer",
        "year": 1980,
        "genre": "Fiksi Sejarah",
        "description": "Perjalanan hidup Minke, seorang pribumi cerdas di era Hindia Belanda yang memperjuangkan keadilan."
    },
    3: {
        "title": "Filosofi Teras",
        "author": "Henry Manampiring",
        "year": 2018,
        "genre": "Self Improvement",
        "description": "Penerapan filsafat Stoisisme kuno untuk mengatasi kekhawatiran dan emosi negatif di era modern."
    },
    4: {
        "title": "Negeri 5 Menara",
        "author": "Ahmad Fuadi",
        "year": 2009,
        "genre": "Pendidikan",
        "description": "Perjalanan enam santri di Pondok Madani dengan mantra ampuh 'Man Jadda Wajada'."
    },
    5: {
        "title": "Cantik Itu Luka",
        "author": "Eka Kurniawan",
        "year": 2002,
        "genre": "Realisme Magis",
        "description": "Kisah tragis sekaligus memukau Dewi Ayu dan anak-anaknya di kota fiktif Halimunda."
    }
}

@app.route("/", methods=["GET", "POST"])
def index():
    selected_book = None
    error_message = None
    searched_id = None

    is_from_param = "id" in request.args
    raw_id = request.args.get("id") if is_from_param else request.form.get("id")

    if raw_id is not None and raw_id.strip() != "":
        searched_id = raw_id.strip()
        try:
            book_id = int(searched_id)

            if book_id < 0:
                if is_from_param:
                    selected_book = {
                        "id": book_id,
                        "title": "📜 Buku Rahasia Penjaga Perpus",
                        "author": "The Archivist",
                        "year": 1337,
                        "genre": "Classified / Secret",
                        "description": f"Selamat! Kamu berhasil menemukan arsip.\n\nFlag: {FLAG}",
                        "is_flag": True
                    }
                else:
                    error_message = "ID Buku tidak valid!"
            elif book_id in BOOKS:
                selected_book = BOOKS[book_id]
                selected_book["id"] = book_id
                selected_book["is_flag"] = False
            else:
                error_message = f"Buku dengan ID {book_id} tidak ditemukan."
        except ValueError:
            error_message = "ID Buku harus berupa angka!"

    return render_template(
        "index.html",
        books=BOOKS,
        selected_book=selected_book,
        error_message=error_message,
        searched_id=searched_id
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
