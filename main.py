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

RAW_LINKS = (
    "1|https://t.me/kabusxdesh/3;"
    "2|https://t.me/kabusxdesh/12;"
    "3|https://t.me/kabusxdesh/49;"
    "4|https://t.me/kabusxdesh/104;"
    "5|https://t.me/kabusxdesh/118;"
    "6|https://t.me/kabusxdesh/120"
)

GECE_PAKETI = set()
EKSTRA_GECE_PAKETI = set()
PAKET_365_BITIS = {4: datetime.now(TZ) + timedelta(days=365)}

_ILK = datetime.now(TZ)
TEMIZLENDI_GECE_GUN = _ILK.date() if _ILK.hour >= 10 else None
TEMIZLENDI_EKSTRA_GUN = _ILK.date() if _ILK.hour >= 13 else None
SON_SONUC = "init"
SON_METIN = None
SON_BASARILI_TS = None


def hesap_listesi():
    items = []
    for part in RAW_LINKS.split(";"):
        hid, url = part.split("|", 1)
        items.append((int(hid), url))
    return items


def aktif_365_hesaplar(simdi):
    return {h for h, b in PAKET_365_BITIS.items() if simdi < b}


def paketleri_kontrol_et(simdi):
    global TEMIZLEND
