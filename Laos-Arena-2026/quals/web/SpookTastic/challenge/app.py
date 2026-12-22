import os
import random
import string
import time
from threading import Thread
from flask import Flask, request, render_template, abort, jsonify, make_response
from flask_socketio import SocketIO

app = Flask(__name__)
app.config["SECRET_KEY"] = os.urandom(24)

socketio = SocketIO(app, cors_allowed_origins="*")

registered_submissions = {}

generate = lambda x: "".join([random.choice(string.hexdigits) for _ in range(x)])
BOT_TOKEN = generate(16)


def blacklist_pass(email):
    email = email.lower()
    blacklist = [
        "script",
        "javascript:",
        "onload",
        "onclick",
        "alert(",
        "prompt(",
        "<iframe",
        "<object",
        "data:text/html",
        "union select",
        "' or '1'='1",
        "../",
    ]
    for keyword in blacklist:
        if keyword in email:
            return False
    return True


def start_bot(client_id):
    from selenium import webdriver
    from selenium.webdriver.chrome.options import Options
    from selenium.webdriver.chrome.service import Service

    host, port = "127.0.0.1", 1337
    HOST = f"http://{host}:{port}"

    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-infobars")
    options.add_argument("--disable-background-networking")
    options.add_argument("--disable-default-apps")
    options.add_argument("--disable-extensions")
    options.add_argument("--disable-gpu")
    options.add_argument("--disable-sync")
    options.add_argument("--disable-translate")
    options.add_argument("--hide-scrollbars")
    options.add_argument("--metrics-recording-only")
    options.add_argument("--mute-audio")
    options.add_argument("--no-first-run")
    options.add_argument("--safebrowsing-disable-auto-update")
    options.add_argument("--user-agent=SpookyAdminBot/1.0")

    if os.path.exists("/usr/bin/chromium-browser"):
        options.binary_location = "/usr/bin/chromium-browser"
    elif os.path.exists("/usr/bin/chromium"):
        options.binary_location = "/usr/bin/chromium"

    service = Service(executable_path="/usr/bin/chromedriver")
    browser = None

    try:
        socketio.emit(
            "bot_status",
            {"status": "launching", "message": "Admin bot diluncurkan. Mempersiapkan browser..."},
            room=client_id,
        )
        browser = webdriver.Chrome(service=service, options=options)

        browser.get(f"{HOST}/")

        flag_content = None
        try:
            with open("flag.txt", "r") as f:
                flag_content = f.read().strip()
        except Exception:
            pass

        browser.add_cookie({
            "name": "flag",
            "value": flag_content,
            "path": "/",
            "httpOnly": False
        })

        socketio.emit(
            "bot_status",
            {"status": "visiting", "message": "Admin bot membuka dan memeriksa pendaftaran Anda"},
            room=client_id,
        )

        browser.get(f"{HOST}/bot?token={BOT_TOKEN}&id={client_id}")

        time.sleep(5)

        socketio.emit(
            "bot_status",
            {"status": "finished", "message": "Admin bot selesai memeriksa pendaftaran. Sesi ditutup."},
            room=client_id,
        )

    except Exception:
        socketio.emit(
            "bot_status",
            {"status": "finished", "message": "Sesi peninjauan oleh admin berakhir."},
            room=client_id,
        )
    finally:
        registered_submissions.pop(client_id, None)
        if browser:
            try:
                browser.quit()
            except Exception:
                pass


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/register", methods=["POST"])
def register():
    if not request.is_json:
        return jsonify({"error": "Content-Type must be application/json"}), 400

    email = request.json.get("email", "")
    client_id = request.json.get("client_id", "")

    if not email:
        return jsonify({"error": "Email tidak boleh kosong!"}), 400

    if not client_id:
        return jsonify({"error": "Koneksi WebSocket belum siap. Silakan muat ulang halaman."}), 400

    if not blacklist_pass(email):
        return jsonify({"error": "WAF Blocked"}), 403

    registered_submissions[client_id] = email
    Thread(target=start_bot, args=(client_id,)).start()
    return jsonify({"success": True, "message": "Pendaftaran diterima! Admin bot sedang memverifikasi..."})


@app.route("/bot")
def bot():
    if request.args.get("token", "") != BOT_TOKEN:
        return abort(404)

    client_id = request.args.get("id", "")
    email = registered_submissions.get(client_id)
    if not email:
        return abort(404)

    response = make_response(render_template("bot.html", emails=[email]))
    response.headers["Content-Security-Policy"] = (
        "default-src 'none'; script-src 'unsafe-inline'; style-src 'self' 'unsafe-inline';"
    )
    return response


@socketio.on("connect")
def on_connect():
    pass


if __name__ == "__main__":
    socketio.run(app, host="0.0.0.0", port=1337, debug=False, allow_unsafe_werkzeug=True)
