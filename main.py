import os
import json
import time
import urllib.request
import urllib.error
from datetime import datetime, timezone, timedelta
from http.server import HTTPServer, BaseHTTPRequestHandler
from threading import Thread

BOT_TOKEN = os.environ.get("BOT_TOKEN", "9180537800:AAFE0VCxfBhacAiCprvpgQUXZf-gbot0LiQ")
CHANNEL_ID = "@kabusxdesh"
MESSAGE_ID = 65

TZ_TR = timezone(timedelta(hours=3))

# Hesap 1 için 1g 12s 25dk geri sayım başlangıç ve bitiş zamanı
HESAP1_BASLANGIC = datetime.now(TZ_TR)
HESAP1_BITIS = HESAP1_BASLANGIC + timedelta(days=1, hours=12, minutes=25)


def format_kalan_sure(bitis_zamani, simdi):
    kalan = bitis_zamani - simdi
    toplam_sn = int(kalan.total_seconds())
    if toplam_sn <= 0:
        return "Süresi Doldu"
    gun = toplam_sn // 86400
    saat = (toplam_sn % 86400) // 3600
    dakika = (toplam_sn % 3600) // 60
    saniye = toplam_sn % 60
    if gun > 0:
        return f"{gun}g {saat}s {dakika}dk {saniye}sn"
    return f"{saat}s {dakika}dk {saniye}sn"


def get_message_text():
    now_tr = datetime.now(TZ_TR)
    time_str = now_tr.strftime("%d.%m.%Y %H:%M:%S")
    hesap1_kalan = format_kalan_sure(HESAP1_BITIS, now_tr)

    musait_hesaplar = [
        "[Hesap 3](https://t.me/kabusxdesh/12)",
        "[Hesap 5](https://t.me/kabusxdesh/19)",
        "[Hesap 7](https://t.me/kabusxdesh/34)",
    ]

    mesgul_hesaplar = [
        "[Hesap 2](https://t.me/kabusxdesh/10) (Gece Paketi)",
        "[Hesap 4](https://t.me/kabusxdesh/14) (Gece Paketi)",
        "[Hesap 6](https://t.me/kabusxdesh/22) (Gece Paketi)",
        "[Hesap 8](https://t.me/kabusxdesh/40) (Gece Paketi)",
        "[Hesap 9](
