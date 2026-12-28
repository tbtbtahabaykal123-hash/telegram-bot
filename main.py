import os
import threading
import time
from datetime import datetime
from zoneinfo import ZoneInfo
import requests
from flask import Flask

BOT_TOKEN = os.getenv("BOT_TOKEN", "9147696617:AAGz676NbYrQNkrxyrJZWTU428y1sV70FEs")
CHANNEL = os.getenv("CHANNEL", "@kabusxdesh")
MESSAGE_ID = int(os.getenv("MESSAGE_ID", "125"))
UPDATE_INTERVAL = int(os.getenv("UPDATE_INTERVAL", "60"))
TZ = ZoneInfo("Europe/Istanbul")

# 1-2-3-4-6 dolu/kapalı, 5 müsait
PACKAGES = {
    1: "Dolu",
    2: "Dolu",
    3: "Dolu",
    4: "Dolu",
    5: "Müsait",
    6: "Dolu",
}

app = Flask(__name__)
last_status = "INIT"


def build_message() -> str:
    now_str = datetime.now(TZ).strftime("%d.%m.%Y %H:%M:%S")
    lines = [
        "<b>KABUSxDESH — Gece Paketleri</b>",
        "",
    ]
    for gece in range(1, 7):
        durum = PACKAGES[gece]
        ikon = "✅" if durum == "Müsait" else "❌"
        lines.append(f"{ikon} {gece} Gece Paketi: <b>{durum}</b>")
    lines.extend([
        "",
        f"Son Güncelleme: <code>{now_str}</code>",
    ])
    return "\n".join(lines)


def update_telegram_message() -> tuple[bool, str]:
    global last_status
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/editMessageText"
    payload = {
        "chat_id": CHANNEL,
        "message_id": MESSAGE_ID,
        "text": build_message(),
        "parse_mode": "HTML",
        "disable_web_page_preview": True,
    }
    try:
        r = requests.post(url, json=payload, timeout=15)
        data = r.json()
        if data.get("ok"):
            last_status = f"OK: {datetime.now(TZ).strftime('%H:%M:%S')}"
            return True, last_status
        desc = data.get("description", "unknown error")
        if "message is not modified" in desc:
            last_status = f"UNCHANGED: {datetime.now(TZ).strftime('%H:%M:%S')}"
            return True, last_status
        last_status = f"ERR: {desc}"
        return False, last_status
    except Exception as exc:
        last_status = f"EXC: {exc}"
        return False, last_status


def worker_loop() -> None:
    while True:
        ok, status = update_telegram_message()
        print(f"[WORKER] ok={ok} status={status}", flush=True)
        time.sleep(UPDATE_INTERVAL)


@app.route("/")
@app.route("/ping")
def ping():
    return "ALIVE OK", 200


@app.route("/force")
def force():
    ok, status = update_telegram_message()
    return f"FORCE ok={ok} status={status}", (200 if ok else 500)


if __name__ == "__main__":
    t = threading.Thread(target=worker_loop, daemon=True)
    t.start()
    port = int(os.getenv("PORT", "10000"))
    app.run(host="0.0.0.0", port=port)
