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

GECE_PAKETI = {1, 5}
EKSTRA_GECE_PAKETI = set()

PAKET_365_BITIS = {
    4: datetime.now(TZ) + timedelta(days=365),
}

BUGUN_ILK = datetime.now(TZ).date()
TEMIZLENDI_GECE_GUN = BUGUN_ILK if datetime.now(TZ).hour >= 10 else None
TEMIZLENDI_EKSTRA_GUN = BUGUN_ILK if datetime.now(TZ).hour >= 13 else None
SON_SONUC = "init"


def aktif_365_hesaplar(simdi):
    return {
        hesap_id
        for hesap_id, bitis in PAKET_365_BITIS.items()
        if simdi < bitis
    }


def paketleri_kontrol_et(simdi):
    global GECE_PAKETI, EKSTRA_GECE_PAKETI, TEMIZLENDI_GECE_GUN, TEMIZLENDI_EKSTRA_GUN
    bugun = simdi.date()

    # Gece Paketi -> 10:00'da müsait kısmına geçer (365 günlük hesap hariç)
    if (simdi.hour, simdi.minute)
