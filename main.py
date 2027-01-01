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

GECE_PAKETI = {1, 2, 3, 4, 5, 6}
EKSTRA_GECE_PAKETI = set()
PAKET_362_BITIS = {4: datetime.now(TZ) + timedelta(days=362)}

_ILK = datetime.now(TZ)
TEMIZLENDI_GECE_GUN = _ILK.date() if _ILK.hour >= 10 else None
TEMIZLENDI_EKSTRA_GUN = _ILK.date() if _ILK.hour >= 13 else None
SON_SONUC = "init"
SON_METIN = None
SON_BASARILI_TS = None


def aktif_362_hesaplar(simdi):
    return {h for h, b in PAKET_362_BITIS.items() if simdi < b}


def paketleri_kontrol_et(simdi):
    global TEMIZLENDI_GECE_GUN, TEMIZLENDI_EKSTRA_GUN
    bugun = simdi.date()

    # Gece Paketi -> her gun 10:00'da Musait'e gecer (362 gunluk hesap haric)
    if (simdi.hour, simdi.minute) >= (10, 0) and TEMIZLENDI_GECE_GUN != bugun:
        if GECE_PAKETI:
            GECE_PAKETI.clear()
            print("AUTO RESET GECE PAKETI 10:00:", bugun, flush=True)
        TEMIZLENDI_GECE_GUN = bugun

    # Ekstra Gece Paketi -> her gun 13:00'da Musait'e gecer
    if (simdi.hour, simdi.minute) >= (13, 0) and TEMIZLENDI_EKSTRA_GUN != bugun:
        if EKSTRA_GECE_PAKETI:
            EKSTRA_GECE_PAKETI.clear()
            print("AUTO RESET EKSTRA GECE PAKETI 13:00:", bugun, flush=True)
        TEMIZLENDI_EKSTRA_GUN = bugun


def satir_html(hesap_id, etiket=None):
    url = html.escape(LINKS[hesap_id], quote=True)
    if etiket:
        return f'• <a href="{url}">Hesap {hesap_id}</a> ({html.escape(etiket)})'
    return f'• <a href="{url}">Hesap {hesap_id}</a>'


def metin(ts_override=None):
    simdi = datetime.now(TZ)
    paketleri_kontrol_et(simdi)
    ts = ts_override or simdi.strftime("%d.%m.%Y %H:%M:%S")
    hesap_362 = aktif_362_hesaplar(simdi)

    musait = []
    mesgul = []
    for i in sorted(LINKS.keys()):
        if i in hesap_362:
            mesgul.append(satir_html(i, "362 Gün"))
        elif i in EKSTRA_GECE_PAKETI:
            mesgul.append(satir_html(i, "Ekstra Gece Paketi"))
        elif i in GECE_PAKETI:
            mesgul.append(satir_html(i, "Gece Paketi"))
        else:
            musait.append(satir_html(i))

    musait_txt = "\n".join(musait) if musait else "Yok"
    mesgul_txt = "\n".join(mesgul) if mesgul else "Yok"

    return "\n".join([
        "KABUS RENT",
        "",
        "<pre>┌──────────────────────┐\n  🟢 Müsait Hesaplar\n└──────────────────────┘</pre>",
        musait_txt,
        "",
        "<pre>┌──────────────────────┐\n  🔴 Meşgul Hesaplar\n└──────────────────────┘</pre>",
        mesgul_txt,
        "",
        f"⏱️ Son Güncelleme: {ts}",
        "",
        "Detay için hesap adına tıklayın.",
        "",
        "Hemen kiralamak için:",
        "✅ @btkabus",
    ])


def gonder(zorla=False):
    global SON_SONUC, SON_METIN, SON_BASARILI_TS
    simdi = datetime.now(TZ)
    ts = simdi.strftime("%d.%m.%Y %H:%M:%S")
    icerik = metin(ts_override=ts)
    icerik_karsilastirma = "\n".join(
        line for line in icerik.splitlines() if not line.startswith("⏱️ Son Güncelleme:")
    )

    if not zorla and icerik_karsilastirma == SON_METIN:
        SON_SONUC = "SKIP_SAME"
        return {"ok": True, "skipped": True}

    url = f"
