import json, os, time, urllib.request
from datetime import datetime, timedelta, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer
from threading import Thread

TOKEN = "9180537800:AAFE0VCxfBhacAiCprvpgQUXZf-gbot0LiQ"
CHAT = "@kabusxdesh"
MSG_ID = 125
TZ = timezone(timedelta(hours=3))
LINKS = {1:"https://t.me/kabusxdesh/3",2:"https://t.me/kabusxdesh/12",3:"https://t.me/kabusxdesh/49",4:"https://t.me/kabusxdesh/104",5:"https://t.me/kabusxdesh/118",6:"https://t.me/kabusxdesh/120"}
GECE_PAKETI = {1, 2, 3, 4, 5, 6}
SON_TEMIZLIK = None

def gece_paketlerini_kontrol_et(simdi):
    global GECE_PAKETI, SON_TEMIZLIK
    bugun = simdi.date()
    if (simdi.hour, simdi.minute) >= (10, 0) and SON_TEMIZLIK != bugun:
        if GECE_PAKETI:
            GECE_PAKETI = set()
            print("AUTO RESET 10:00:", bugun, flush=True)
        SON_TEMIZLIK = bugun

def metin():
    t = datetime.now(TZ)
    gece_paketlerini_kontrol_et(t)
    ts = t.strftime("%d.%m.%Y %H:%M:%S")
    m = [f"• [Hesap {i}]({LINKS[i]})" for i in range(1,7) if i not in GECE_PAKETI]
    d = [f"• [Hesap {i}]({LINKS[i]}) (Gece Paketi)" for i in range(1,7) if i in GECE_PAKETI]
    m_txt, d_txt = ("\n".join(m) or "Yok"), ("\n".join(d) or "Yok")
    return "KABUS RENT\n\n┌──────────────────────┐\n  🟢 Müsait Hesaplar\n└──────────────────────┘\n\n" + m_txt + "\n\n┌──────────────────────┐\n  🔴 Meşgul Hesaplar\n└──────────────────────┘\n\n" + d_txt + f"\n\n⏱️ Son Güncelleme: {ts}\n\nDetay için hesap adına tıklayın.\n\nHemen kiralamak için:\n✅ @btkabus"

def gonder():
    payload = {"chat_id":CHAT,"message_id":MSG_ID,"text":metin(),"parse_mode":"Markdown","link_preview_options":{"is_disabled":True}}
    req = urllib.request.Request(f"
