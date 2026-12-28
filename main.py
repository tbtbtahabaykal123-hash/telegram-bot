import json
import os
import sys
import time
import traceback
import urllib.request
from datetime import datetime, timedelta, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer
from threading import Thread

TOKEN = os.environ.get("BOT_TOKEN", "9147696617:AAGz676NbYrQNkrxyrJZWTU428y1sV70FEs")
CHAT = "@kabusxdesh"
MSG_ID = 125
TZ = timezone(timedelta(hours=3))
LINKS = {
    1: "https://t.me/kabusxdesh/3",
    2: "https://t.me/kabusxdesh/12",
    3: "https://t.me/kabusxdesh/49",
    4: "https://t.me/kabusxdesh/104",
    5: "https://t.me/kabusxdesh/118",
    6: "https://t.me/kabusxdesh/120",
}
GECE_PAKETI = {1, 2, 3, 4, 5, 6}
TEMIZLENDI_GUN = None
SON_SONUC = "init"


def gece_paketlerini_kontrol_et(simdi):
    global GECE_PAKETI, TEMIZLENDI_GUN
    bugun = simdi.date()
    if simdi.hour == 10 and simdi.minute < 5 and TEMIZLENDI_GUN != bugun:
        if GECE_PAKETI:
            GECE_PAKETI = set()
            print("AUTO RESET 10:00:", bugun, flush=True)
        TEMIZLENDI_GUN = bugun


def metin():
    t = datetime.now(TZ)
    gece_paketlerini_kontrol_et(t)
    ts = t.strftime("%d.%m.%Y %H:%M:%S")
    m = [
        f"• [Hesap {i}]({LINKS[i]})"
        for i in range(1, 7)
        if i not in GECE_PAKETI
    ]
    d = [
        f"• [Hesap {i}]({LINKS[i]}) (Gece Paketi)"
        for i in range(1, 7)
        if i in GECE_PAKETI
    ]
    m_txt = "\n".join(m) if m else "Yok"
    d_txt = "\n".join(d) if d else "Yok"
    satirlar = [
        "KABUS RENT",
        "",
        "┌──────────────────────┐",
        "  🟢 Müsait Hesaplar",
        "└──────────────────────┘",
        "",
        m_txt,
        "",
        "┌──────────────────────┐",
        "  🔴 Meşgul Hesaplar",
        "└──────────────────────┘",
        "",
        d_txt,
        "",
        f"⏱️ Son Güncelleme: {ts}",
        "",
        "Detay için hesap adına tıklayın.",
        "",
        "Hemen kiralamak için:",
        "✅ @btkabus",
    ]
    return "\n".join(satirlar)


def gonder():
    global SON_SONUC
    api_url = f"https://api.telegram.org/bot{TOKEN}/editMessageText"
    payload = {
        "chat_id": CHAT,
        "message_id": MSG_ID,
        "text": metin(),
        "parse_mode": "Markdown",
        "link_preview_options": {"is_disabled": True},
    }
    body = json.dumps(payload).encode("utf-8")
    headers = {"Content-Type": "application/json"}
    req = urllib.request.Request(api_url, data=body, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            res = json.loads(r.read().decode("utf-8"))
            SON_SONUC = "OK"
            print("OK:", res, flush=True)
            return res
    except Exception as e:
        SON_SONUC = f"ERR: {e}"
        print("ERR:", e, flush=True)
        return {"ok": False, "err": str(e)}


def dongu():
    time.sleep(3)
    gonder()
    while True:
        time.sleep(60)
        gonder()


class ReusableHTTPServer(HTTPServer):
    allow_reuse_address = True


class H(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/force":
            res = gonder()
            msg = str(res)
        else:
            msg = f"ALIVE {SON_SONUC}"
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write(msg.encode("utf-8"))

    def log_message(self, *a):
        return


def main():
    raw_port = os.environ.get("PORT", "10000")
    try:
        port = int(raw_port)
    except ValueError:
        port = 10000
    print("STARTING ON PORT:", port, flush=True)
    server = ReusableHTTPServer(("0.0.0.0", port), H)
    Thread(target=dongu, daemon=True).start()
    server.serve_forever()


if __name__ == "__main__":
    try:
        main()
    except Exception:
        sys.stderr.write("TRACEBACK:\n" + traceback.format_exc() + "\n")
        sys.stderr.flush()
        raise
