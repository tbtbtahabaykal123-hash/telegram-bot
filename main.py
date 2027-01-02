import html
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
MSG_ID = 168
TZ = timezone(timedelta(hours=3))

LINKS = [
    (1, "https://t.me/kabusxdesh/3"),
    (2, "https://t.me/kabusxdesh/12"),
    (3, "https://t.me/kabusxdesh/49"),
    (4, "https://t.me/kabusxdesh/104"),
    (5, "https://t.me/kabusxdesh/118"),
    (6, "https://t.me/kabusxdesh/120"),
]

GECE_PAKETI = set()
EKSTRA_GECE_PAKETI = set()
PAKET_362_BITIS = {}

_ILK = datetime.now(TZ)
TEMIZLENDI_GECE_GUN = _ILK.date() if _ILK.hour >= 10 else None
TEMIZLENDI_EKSTRA_GUN = _ILK.date() if _ILK.hour >= 13 else None
SON_SONUC = "init"
SON_METIN = None
SON_BASARILI_TS = None

YESIL = "\U0001F7E2"
KIRMIZI = "\U0001F534"
SAAT = "\u23F1\uFE0F"
ONAY = "\u2705"
NOKTA = "\u2022"

KUTU_MUSAIT = (
    "<pre>\u250C\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500"
    "\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2510\n"
    "  " + YESIL + " M\u00FCsait Hesaplar\n"
    "\u2514\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500"
    "\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2518</pre>"
)

KUTU_MESGUL = (
    "<pre>\u250C\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500"
    "\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2510\n"
    "  " + KIRMIZI + " Me\u015Fgul Hesaplar\n"
    "\u2514\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500"
    "\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2518</pre>"
)


def aktif_362_hesaplar(simdi):
    return {h for h, b in PAKET_362_BITIS.items() if simdi < b}


def paketleri_kontrol_et(simdi):
    global TEMIZLENDI_GECE_GUN, TEMIZLENDI_EKSTRA_GUN
    bugun = simdi.date()

    if (simdi.hour, simdi.minute) >= (10, 0) and TEMIZLENDI_GECE_GUN != bugun:
        if GECE_PAKETI:
            GECE_PAKETI.clear()
            print("AUTO RESET GECE PAKETI 10:00:", bugun, flush=True)
        TEMIZLENDI_GECE_GUN = bugun

    if (simdi.hour, simdi.minute) >= (13, 0) and
