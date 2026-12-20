import json
import os
import time
import urllib.request
from datetime import datetime, timedelta, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer
from threading import Thread

TOKEN = "9180537800:AAFE0VCxfBhacAiCprvpgQUXZf-gbot0LiQ"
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

GECE_PAKETI = set()


def metin_olustur():
    tarih = datetime.now(TZ).strftime("%d.%m.%Y %H:%M:%S")
    musait = [f"• [Hesap {i}]({LINKS[i]})" for i in range(1, 7) if i not in GECE_PAKETI]
    mesgul = [f"• [Hesap {i}]({LINKS[i]}) (Gece Paketi)" for i in range(1, 7) if i in GECE_PAKETI]
    m_txt = "\n".join(musait) if musait else "Yok"
    d_txt = "\n".join(mesgul) if mesgul else "Yok"
    lines = [
        "KABUS RENT",
        "┌──────────────────────┐",
        "  🟢 Müsait Hesaplar",
        "└──────────────────────┘",
        m_txt,
        "┌──────────────────────┐",
        "  🔴 Meşgul Hesaplar",
        "└──────────────────────┘",
        d_txt,
        f"⏱️ Son Güncelleme: {tarih}",
        "Detay için hesap adına tıklayın.",
        "Hemen kiralamak için:",
        "✅ @btkabus",
    ]
    return "\n\n".join(lines)


def gonder():
    url = f"https://api.telegram.org/bot{TOKEN}/editMessageText"
    payload = {
        "chat_id": CHAT,
        "message_id": MSG_ID,
        "text": metin_olustur(),
        "parse_mode": "Markdown",
        "disable_web_page_preview": True,
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            res = json.loads(r.read().decode("utf-8"))
            print("OK:", res, flush=True)
            return res
    except Exception as e:
        print("ERR:", e, flush=True)
        return {"ok": False, "err": str(e)}


def dongu():
    time.sleep(5)
    gonder()
    while True:
        time.sleep(60)
        gonder()


class ReqHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        res = gonder()
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write(str(res).encode("utf-8"))

    def log_message(self, fmt, *args):
        return


def main():
    Thread(target=dongu, daemon=True).start()
    port = int(os.environ.get("PORT", 10000))
    HTTPServer(("0.0.0.0", port), ReqHandler).serve_forever()


if __name__ == "__main__":
    main()
