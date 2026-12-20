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
    simdi = datetime.now(TZ)
    tarih = simdi.strftime("%d.%m.%Y %H:%M:%S")

    musait = []
    mesgul = []

    for i in range(1, 7):
        link = LINKS[i]
        if i in GECE_PAKETI:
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
        f"⏱️ Son Güncelleme: {tarih
