import os
import json
import time
import urllib.request
import urllib.error
from datetime import datetime, timezone, timedelta
from http.server import HTTPServer, BaseHTTPRequestHandler
from threading import Thread

BOT_TOKEN = "9180537800:AAFE0VCxfBhacAiCprvpgQUXZf-gbot0LiQ"
CHANNEL_ID = "@kabusxdesh"
MESSAGE_ID = 65
TR_OFFSET = timezone(timedelta(hours=3))
H1_END = datetime.now(TR_OFFSET) + timedelta(days=1, hours=12, minutes=25)


def kalan_metin(bitis, simdi):
    sn = int((bitis - simdi).total_seconds())
    if sn <= 0:
        return "Bitti"
    g = sn // 86400
    s = (sn % 86400) // 3600
    d = (sn % 3600) // 60
    r = sn % 60
    if g > 0:
        return f"{g}g {s}s {d}dk {r}sn"
    return f"{s}s {d}dk {r}sn"


def mesaj_hazirla():
    simdi = datetime.now(TR_OFFSET)
    saat_str = simdi.strftime("%d.%m.%Y %H:%M:%S")
    h1_durum = kalan_metin(H1_END, simdi)

    musait = [
        "Hesap 3 -> https://t.me/kabusxdesh/12",
        "Hesap 5 -> https://t.me/kabusxdesh/19",
        "Hesap 7 -> https://t.me/kabusxdesh/34",
    ]

    mesgul = [
        "Hesap 2 (Gece Paketi) -> https://t.me/kabusxdesh/10",
        "Hesap 4 (Gece Paketi) -> https://t.me/kabusxdesh/14",
        "Hesap 6 (Gece Paketi) -> https://t.me/kabusxdesh/22",
        "Hesap 8 (Gece Paketi) -> https://t.me/kabusxdesh/40",
        "Hesap 9 (Gece Paketi) -> https://t.me/kabusxdesh/49",
    ]

    if h1_durum == "Bitti":
        musait.append("Hesap 1 -> https://t.me/kabusxdesh/3")
    else:
        mesgul.append(f"Hesap 1 ({h1_durum}) -> https://t.me/kabusxdesh/3")

    musait.sort()
    mesgul.sort()

    m_str = "\n".join(musait)
    d_str = "\n".join(mesgul)

    lines = [
        "KABUS RENT",
        "",
        "🟢 Müsait Hesaplar",
        m_str if m_str else "Yok",
        "",
        "🔴 Meşgul Hesaplar",
        d_str if d_str else "Yok",
        "",
        f"⏱️ Son Güncelleme: {saat_str}",
        "",
        "Hemen kiralamak için:",
        "✅ @btkabus",
    ]
    return "\n".join(lines)


def mesaj_guncelle():
    api_url = f"https://api.telegram.org/bot{BOT_TOKEN}/editMessageText"
    body_obj = {
        "chat_id": CHANNEL_ID,
        "message_id": MESSAGE_ID,
        "text": mesaj_hazirla(),
        "disable_web_page_preview": True,
    }
    raw_data = json.dumps(body_obj
