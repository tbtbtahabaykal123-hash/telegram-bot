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
    8: "https://t.me/kabusxdesh/0",  # Hesap 8 mesaj linkini buraya yaz
}

GECE_PAKETI = set()
EKSTRA_GECE_PAKETI = {8}

TEMIZLENDI_GECE_GUN = None
TEMIZLENDI_EKSTRA_GUN = None
SON_SONUC = "init"


def paketleri_kontrol_et(simdi):
    global GECE_PAKETI, EKSTRA_GECE_PAKETI, TEMIZLENDI_GECE_GUN, TEMIZLENDI_EKSTRA_GUN
    bugun = simdi.date()

    # Gece Paketi -> 10:00'da müsait kısmına geçer
    if (simdi.hour, simdi.minute) >= (10, 0) and TEMIZLENDI_GECE_GUN != bugun:
        if GECE_PAKETI:
            GECE_PAKETI.clear()
            print("AUTO RESET
