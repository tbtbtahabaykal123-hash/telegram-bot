import os
import json
import time
import urllib.request
import urllib.error
from datetime import datetime, timezone, timedelta
from http.server import HTTPServer, BaseHTTPRequestHandler
from threading import Thread

BOT_TOKEN = os.environ.get("BOT_TOKEN", "9180537800:AAFE0VCxfBhacAiCprvpgQUXZf-gbot0LiQ")
CHANNEL_ID = "@kabusxdesh"
MESSAGE_ID = 65

TZ_TR = timezone(timedelta(hours=3))
HESAP1_BITIS = datetime.now(TZ_TR) + timedelta(days=1, hours=12, minutes=25)


def format_kalan_sure(bitis_zamani, simdi):
    toplam_sn = int((bitis_zamani - simdi).total_seconds())
    if toplam_sn <= 0:
        return "Süresi Doldu"
    gun = toplam_sn // 86400
    saat = (toplam_sn % 86400) // 3600
    dakika = (toplam_sn % 3600) // 60
    saniye = toplam_sn % 60
    if gun > 0:
        return f"{gun}g {saat}s {dakika}dk {saniye}sn"
    return f"{saat}s {dakika}dk {saniye}sn"


def get_message_text():
    now_tr = datetime.now(TZ_TR)
    time_str = now_tr.strftime("%d.%m.%Y %H:%M:%S")
    hesap1_kalan = format_kalan_sure(HESAP1_BITIS, now_tr)

    musait_satirlari = [
        "Hesap 3 -> https://t.me/kabusxdesh/12",
        "Hesap 5 -> https://t.me/kabusxdesh/19",
        "Hesap 7 -> https://t.me/kabusxdesh/34",
    ]

    mesgul_satirlari = [
        "Hesap 2 (Gece Paketi) -> https://t.me/kabusxdesh/10",
        "Hesap 4 (Gece Paketi) -> https://t.me/kabusxdesh/14",
        "Hesap 6 (Gece Paketi) -> https://t.me/kabusxdesh/22",
        "Hesap 8 (Gece Paketi) -> https://t.me/kabusxdesh/40",
        "Hesap 9 (Gece Paketi) -> https://t.me/kabusxdesh/49",
    ]

    if hesap1_kalan == "Süresi Doldu":
        musait_satirlari.append("Hesap 1 -> https://t.me/kabusxdesh/3")
    else:
        mesgul_satirlari.append(f"Hesap 1 ({hesap1_kalan}) -> https://t.me/kabusxdesh/3")

    musait_satirlari.sort(key=lambda s: int(s.split("Hesap ")[1].split(" ")[0]))
    mesgul_satirlari.sort(key=lambda s: int(s.split("Hesap ")[1].split(" ")[0]))

    musait_text = "\n".join(musait_satirlari) if musait_satirlari else "Yok"
    mesgul_text = "\n".join(mesgul_satirlari) if mesgul_satirlari else "Yok"

    return (
        "KABUS RENT\n\n"
        "┌──────────────────────┐\n"
        "  🟢 Müsait Hesaplar\n"
        "└──────────────────────┘\n\n"
        f"{musait_text}\n\n"
        "┌──────────────────────┐\n"
        "  🔴 Meşgul Hesaplar\n"
        "└──────────────────────┘\n\n"
        f"{mesgul_text}\n\n"
        f"⏱️ Son Güncelleme: {time_str}\n\n"
        "Linklere tıklayarak hesaplara hızlı bir şekilde ulaşabilirsiniz.\n\n"
        "Hemen kiralamak için;\n"
        "✅ @btkabus"
    )


def update_telegram_message():
    if not BOT_TOKEN:
        print("HATA: BOT_TOKEN eksik", flush=True)
        return {"ok": False, "error": "BOT_TOKEN eksik"}

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/editMessageText"
    payload = {
        "chat_id": CHANNEL_ID,
        "message_id": MESSAGE_ID,
        "text": get_message_text(),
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
        with urllib.request.urlopen(req, timeout=15) as response:
            res = json.loads(response.read().decode("utf-8"))
            print("Telegram Yaniti:", res, flush=True)
            return res
    except urllib.error.HTTPError as e:
        err_body = e.read().decode("utf-8", errors="replace")
        print(f"Telegram HTTP Hatasi {e.code}: {err_body}", flush=True)
        return {"ok": False, "status": e.code, "detail": err_body}
    except Exception as e:
        print(f"Genel Hata: {e}", flush=True)
        return {"ok": False, "error": str(e)}


def auto_loop():
    time.sleep(5)
    update_telegram_message()
    while True:
        time.sleep(60)
        update_telegram_message()


class SimpleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        status = update_telegram_message()
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write(f"Durum: {status}".
