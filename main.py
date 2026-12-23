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

GECE_PAKETI = {1, 3, 4, 6}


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
        "Hemen kiralamak
