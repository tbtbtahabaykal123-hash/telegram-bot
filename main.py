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

GECE_PAKETI = {3}
EKSTRA_GECE_PAKETI = set()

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
    simdi = datetime.now(TZ)
    paketleri_kontrol_et(simdi)
    ts = simdi.strftime("%d.%m.%Y %H:%M:%S")

    musait = []
    mesgul = []
    for i in sorted(LINKS.keys()):
        if i in EKSTRA_GECE_PAKETI:
            mesgul.append(f"• [Hesap {i}]({LINKS[i]}) (Ekstra Gece Paketi)")
        elif i in GECE_PAKETI:
            mesgul.append(f"• [Hesap {i}]({LINKS[i]}) (Gece
