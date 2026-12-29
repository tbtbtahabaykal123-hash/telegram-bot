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
EKSTRA_GECE_PAKETI = {3}

TEMIZLENDI_GECE_GUN = None
TEMIZLENDI_EKSTRA_GUN = None
SON_SONUC = "init"


def paketleri_kontrol_et(simdi):
    global GECE_PAKETI, EKSTRA_GECE_PAKETI, TEMIZLENDI_GECE_GUN, TEMIZLENDI_EKSTRA_GUN
    bugun = simdi.date()

    if (simdi.hour, simdi.minute) >= (10, 0) and TEMIZLENDI_GECE_GUN != bugun:
        if GECE_PAKETI:
            GECE_PAKETI.clear()
            print("AUTO RESET GECE PAKETI 10:00:", bugun, flush=True)
        TEMIZLENDI_GECE_GUN = bugun

    if (simdi.hour, simdi.minute) >= (13, 0) and TEMIZLENDI_EKSTRA_GUN != bugun:
        if EKSTRA_GECE_PAKETI:
            EKSTRA_GECE_PAKETI.clear()
            print("AUTO RESET EKSTRA GECE PAKETI 13:00:", bugun, flush=True)
        TEMIZLENDI_EKSTRA_GUN = bugun


def metin():
    t = datetime.now(TZ)
    paketleri_kontrol_et(t)
    ts = t.strftime("%d.%m.%Y %H:%M:%S")
    sirali_idler = sorted(LINKS.keys())

    m = [
        f"• [Hesap {i}]({LINKS[i]})"
        for i in sirali_idler
        if i not in GECE_PAKETI and i not in EKSTRA_GECE_PAKETI
    ]
    d = []
    for i in sirali_idler:
        if i in EKSTRA_GECE_PAKETI:
            d.append(f"• [Hesap {i}]({LINKS[i]}) (Ekstra Gece Paketi)")
        elif i in GE
