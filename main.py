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

GECE_PAKETI = {1, 2, 3, 5}
EKSTRA_GECE_PAKETI = set()

PAKET_365_BITIS = {
    4: datetime.now(TZ) + timedelta(days=365),
}

BUGUN_ILK = datetime.now(TZ).date()
TEMIZLENDI_GECE_GUN = BUGUN_ILK if datetime.now(TZ).hour >= 10 else None
TEMIZLENDI_EKSTRA_GUN = BUGUN_ILK if datetime.now(TZ).hour >= 13 else None
SON_SONUC = "init"


def aktif_365_hesaplar(simdi):
    return {
        hesap_id
        for hesap_id, bitis in PAKET_365_BITIS.items()
        if simdi < bitis
    }


def paketleri_kontrol_et(simdi):
    global GECE_PAKETI, EKSTRA_GECE_PAKETI, TEMIZLENDI_GECE_GUN, TEMIZLENDI_EKSTRA_GUN
    bugun = simdi.date()

    # Gece Paketi -> 10:00'da müsait kısmına geçer (365 günlük hesap hariç)
    if (simdi.hour, simdi.minute) >= (10, 0) and TEMIZLENDI_GECE_GUN != bugun:
        if GECE_PAKETI:
            GECE_PAKETI.clear()
            print("AUTO RESET GECE PAKETI 10:00:", bugun, flush=True)
        TEMIZLENDI_GECE_GUN = bugun

    # Ekstra Gece Paketi -> 13:00'da müsait kısmına geçer
    if (simdi.hour, simdi.minute) >= (13, 0) and TEMIZLENDI_EKSTRA_GUN != bugun:
        if EKSTRA_GECE_PAKETI:
            EKSTRA_GECE_PAKETI.clear()
            print("AUTO RESET EKSTRA GECE PAKETI 13:00:", bugun, flush=True)
        TEMIZLENDI_EKSTRA_GUN = bugun


def satir_hazirla(hesap_id, etiket=None):
    link = LINKS[hesap_id]
    if etiket:
        return f"• [Hesap {hesap_id}]({link}) ({etiket})"
    return f"• [Hesap {hesap_id}]({link})"


def metin():
    simdi = datetime.now(TZ)
    paketleri_kontrol_et(simdi)
    ts = simdi.strftime("%d.%m.%Y %H:%M:%S")
    hesap_365 = aktif_365_hesaplar(simdi)

    musait = []
    mesgul = []
    for i in sorted(LINKS.keys()):
        if i in hesap_365:
            mesgul.append(satir_hazirla(i, "365 Gün"))
        elif i in EKSTRA_GECE_PAKETI:
            mesgul.append(satir_hazirla(i, "Ekstra Gece Paketi"))
        elif i in GECE_PAKETI:
            mesgul.append(satir_hazirla(i, "Gece Paketi"))
        else:
            musait.append(satir_hazirla(i))

    musait_txt = "\n".join(musait) if musait else "Yok"
    mesgul_txt = "\n".join(mesgul) if mesgul else "Yok"

    satirlar = [
        "KABUS RENT",
        "",
        "┌──────────────────────┐",
        "  🟢 Müsait Hesaplar",
        "└──────────────────────┘",
        "",
        musait_txt,
        "",
        "┌──────────────────────┐",
        "  🔴 Meşgul Hesaplar",
        "└──────────────────────┘",
        "",
        mesgul_txt,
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
    url = f"https://api.telegram.org/bot{TOKEN}/editMessageText"
    payload = {
        "chat_id": CHAT,
        "message_id": MSG_ID,
        "text": metin(),
        "parse_mode": "Markdown",
        "link_preview_options": {"is_disabled": True},
    }
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            res = json.loads(resp.read().decode("utf-8"))
            SON_SONUC = "OK"
            print("OK:", res, flush=True)
            return res
    except Exception as exc:
        SON_SONUC = f"ERR: {exc}"
        print("ERR:", exc, flush=True)
        return {"ok": False, "err": str(exc)}


def dongu():
    time.sleep(3)
    gonder()
    while True:
        time.sleep(60)
        gonder()


class ReusableHTTPServer(HTTPServer):
    allow_reuse_address = True


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        simdi = datetime.now(TZ)
        if self.path == "/force":
            body = str(gonder())
        elif self.path == "/debug":
            body = (
                f"GECE={sorted(GECE_PAKETI)} "
                f"EKSTRA={sorted(EKSTRA_GECE_PAKETI)} "
                f"PAKET_365={sorted(aktif_365_hesaplar(simdi))} "
                f"SON={SON_SONUC}"
            )
        else:
            body = f"ALIVE {SON_SONUC}"

        raw = body.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def log_message(self, *args):
        return


def main():
    raw_port = os.environ.get("PORT", "10000")
    try:
        port = int(raw_port)
    except ValueError:
        port = 10000
    print("STARTING ON PORT:", port, "GECE:", sorted(GECE_PAKETI), flush=True)
    server = ReusableHTTPServer(("0.0.0.0", port), Handler)
    Thread(target=dongu, daemon=True).start()
    server.serve_forever()


if __name__ == "__main__":
    try:
        main()
    except Exception:
        sys.stderr.write("TRACEBACK:\n" + traceback.format_exc() + "\n")
        sys.stderr.flush()
        raise
