import json
import os
import time
import urllib.request
from datetime import datetime, timedelta, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer
from threading import Thread

TOKEN = "9147696617:AAGz676NbYrQNkrxyrJZWTU428y1sV70FEs"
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
    m = ["• [" + "Hesap " + str(i) + "](" + LINKS[i]
