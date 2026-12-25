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
GECE_PAKETI = {1, 2, 3, 4, 5, 6}
SON_TEMIZLIK = None


def gece_paketlerini_kontrol_et(simdi):
    global GECE_PAKETI, SON_TEMIZLIK
    bugun = simdi.date()
    if (simdi.hour, simdi.minute) >= (10, 0) and SON_TEMIZLIK != bugun:
        if GECE_PAKETI:
            GECE_PAKETI = set()
            print("AUTO RESET 10:00:", bugun, flush=True)
        SON_TEMIZLIK = bugun


def metin():
    t = datetime.now(TZ)
    gece_paketlerini_kontrol_et(t)
    ts = t.strftime("%d.%m.%Y %H:%M:%S")
    m = ["• [" + "Hesap " + str(i) + "](" + LINKS[i] + ")" for i in range(1, 7) if i not in GECE_PAKETI]
    d = ["• [" + "Hesap " + str(i) + "](" + LINKS[i] + ") (Gece Paketi)" for i in range(1, 7) if i in GECE_PAKETI]
    m_txt = "\n".join(m) if m else "Yok"
    d_txt = "\n".join(d) if d else "Yok"
    return (
        "KABUS RENT\n\n"
        "┌──────────────────────┐\n"
        "  🟢 Müsait Hesaplar\n"
        "└──────────────────────┘\n\n"
        + m_txt
        + "\n\n┌──────────────────────┐\n"
        "  🔴 Meşgul Hesaplar\n"
        "└──────────────────────┘\n\n"
        + d_txt
        + "\n\n⏱️ Son Güncelleme: "
        + ts
        + "\n\nDetay için hesap adına tıklayın.\n\n"
        "Hemen kiralamak için:\n"
        "✅ @btkabus"
    )


def gonder():
    api_url = "https://api.telegram.org/bot" + TOKEN + "/editMessageText"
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


class H(BaseHTTPRequestHandler):
    def do_GET(self):
        res = gonder()
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write(str(res).encode("utf-8"))

    def log_message(self, *a):
        return


if __name__ == "__main__":
    Thread(target=dongu, daemon=True).start()
    port = int(os.environ.get("PORT", 10000))
    HTTPServer(("0.0.0.0", port), H).serve_forever()
