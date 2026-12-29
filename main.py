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
GECE_PAKETI = set()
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
        "message_id": MSG_
