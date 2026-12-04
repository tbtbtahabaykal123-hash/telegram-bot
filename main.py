import json
import os
import time
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer
from threading import Thread

TOKEN = "9180537800:AAFE0VCxfBhacAiCprvpgQUXZf-gbot0LiQ"
CHAT = "@kabusxdesh"
MSG_ID = 65
TZ = timezone(timedelta(hours=3))
END_H1 = datetime.now(TZ) + timedelta(days=1, hours=12, minutes=25)

LINKS = {
    1: "https://t.me/kabusxdesh/3",
    2: "https://t.me/kabusxdesh/10",
    3: "https://t.me/kabusxdesh/12",
    4: "https://t.me/kabusxdesh/14",
    5: "https://t.me/kabusxdesh/19",
    6: "https://t.me/kabusxdesh/22",
    7: "https://t.me/kabusxdesh/34",
    8: "https://t.me/kabusxdesh/40",
    9: "https://t.me/kabusxdesh/49",
}

GECE_PAKETI = {2, 4, 6, 8, 9}


def kalan(bitis, simdi):
    sec = int((bitis - simdi).total_seconds())
    if sec <= 0:
        return None
    g = sec // 86400
    s = (sec % 86400) // 3600
    d = (sec % 3600) // 60
    sn = sec % 60
    if g > 0:
        return f"{g}g {s}s {d}dk {sn}sn"
    return f"{s}s {d}dk {sn}sn"


def metin_olustur():
    simdi = datetime.now(TZ)
    tarih = simdi.strftime("%d.%m.%Y %H:%M:%S")
    h1_kalan = kalan(END_H1, simdi)

    musait = []
    mesgul = []

    for i in range(1, 10):
        link = LINKS[i]
        if i == 1 and h1_kalan:
            mesgul.append(f"• [Hesap 1]({link}) ({h1_kalan})")
        elif i in GECE_PAKETI:
            mesgul.append(f"• [Hesap {i}]({link}) (Gece Paketi)")
        else:
            musait.append(f"• [Hesap {i}]({link})")

    m_txt = "\n".join(musait) if musait else "Yok"
    d_txt = "\n".join(mesgul) if mesgul else "Yok"

    return (
        "KABUS RENT\n\n"
        "┌──────────────────────┐\n"
        "  🟢 Müsait Hesaplar\n"
        "└──────────────────────┘\n\n"
        f"{m_txt}\n\n"
        "┌──────────────────────┐\n"
        "  🔴 Meşgul Hesaplar\n"
        "└──────────────────────┘\n\n"
        f"{d_txt}\n\n"
        f"⏱️ Son Güncelleme: {tarih}\n\n"
        "Hesap isimlerine tıklayarak detaya gidebilirsiniz.\n\n"
        "Hemen kiralamak için:\n"
        "✅ @btkabus"
    )


def gonder():
    url = f"https://api.telegram.org/bot{TOKEN}/editMessageText"
    payload = {
        "chat_id": CHAT,
        "message_id": MSG_ID,
        "text": metin_olustur(),
        "parse_mode": "Markdown",
        "disable_web_page_preview": True,
    }
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            res = json.loads(r.read().decode("utf-8"))
            print("OK:", res, flush=True)
            return res
    except urllib.error.HTTPError as e:
        err = e.read().decode("utf-8", errors="replace")
        print("HTTP ERR:", e.code, err, flush=True)
        return {"ok": False, "code": e.code, "err": err}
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
    srv = HTTPServer(("0.0.0.0", port), ReqHandler)
    print("PORT:", port, flush=True)
    srv.serve_forever()


if __name__ == "__main__":
    main()
