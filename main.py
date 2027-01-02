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
PAKET_362_BITIS = {}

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

    if (simdi.hour, simdi.minute) >= (13, 0) and TEMIZLENDI_EKSTRA_GUN != bugun:
        if EKSTRA_GECE_PAKETI:
            EKSTRA_GECE_PAKETI.clear()
            print("AUTO RESET EKSTRA GECE PAKETI 13:00:", bugun, flush=True)
        TEMIZLENDI_EKSTRA_GUN = bugun


def satir_html(hesap_id, raw_url, etiket=None):
    url = html.escape(raw_url, quote=True)
    if etiket:
        return "\u2022 <a href=\"{}\">Hesap {}</a> ({})".format(
            url, hesap_id, html.escape(etiket)
        )
    return "\u2022 <a href=\"{}\">Hesap {}</a>".format(url, hesap_id)


def metin(ts_override=None):
    simdi = datetime.now(TZ)
    paketleri_kontrol_et(simdi)
    ts = ts_override or simdi.strftime("%d.%m.%Y %H:%M:%S")
    hesap_362 = aktif_362_hesaplar(simdi)

    musait = []
    mesgul = []
    for i, raw_url in hesap_listesi():
        if i in hesap_362:
            mesgul.append(satir_html(i, raw_url, "362 G\u00FCn"))
        elif i in EKSTRA_GECE_PAKETI:
            mesgul.append(satir_html(i, raw_url, "Ekstra Gece Paketi"))
        elif i in GECE_PAKETI:
            mesgul.append(satir_html(i, raw_url, "Gece Paketi"))
        else:
            musait.append(satir_html(i, raw_url))

    musait_txt = "\n".join(musait) if musait else "Yok"
    mesgul_txt = "\n".join(mesgul) if mesgul else "Yok"

    kutu_musait = (
        "<pre>\u250C" + ("\u2500" * 22) + "\u2510\n"
        "  \U0001F7E2 M\u00FCsait Hesaplar\n"
        "\u2514" + ("\u2500" * 22) + "\u2518</pre>"
    )
    kutu_mesgul = (
        "<pre>\u250C" + ("\u2500" * 22) + "\u2510\n"
        "  \U0001F534 Me\u015Fgul Hesaplar\n"
        "\u2514" + ("\u2500" * 22) + "\u2518</pre>"
    )

    return "\n".join([
        "<b>KABUS RENT</b>",
        "",
        kutu_musait,
        musait_txt,
        "",
        kutu_mesgul,
        mesgul_txt,
        "",
        "\u23F1\uFE0F Son G\u00FCncelleme: " + ts,
        "",
        "Detay i\u00E7in hesap ad\u0131na t\u0131klay\u0131n.",
        "",
        "Hemen kiralamak i\u00E7in:",
        "\u2705 @btkabus",
    ])


def gonder(zorla=False):
    global SON_SONUC, SON_METIN, SON_BASARILI_TS
    simdi = datetime.now(TZ)
    ts = simdi.strftime("%d.%m.%Y %H:%M:%S")
    icerik = metin(ts_override=ts)
    icerik_karsilastirma = "\n".join(
        line for line in icerik.splitlines() if "Son G\u00FCncelleme:" not in line
    )

    if not zorla and icerik_karsilastirma == SON_METIN:
        SON_SONUC = "SKIP_SAME"
        return {"ok": True, "skipped": True}

    url = "https://api.telegram.org/bot{}/editMessageText".format(TOKEN)
    payload = {
        "chat_id": CHAT,
        "message_id": MSG_ID,
        "text": icerik,
        "parse_mode": "HTML",
        "link_preview_options": {"is_disabled": True},
    }
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            res = json.loads(resp.read().decode("utf-8"))
            if res.get("ok"):
                SON_SONUC = "OK"
                SON_METIN = icerik_karsilastirma
                SON_BASARILI_TS = ts
            else:
                SON_SONUC = "API_ERR: {}".format(res)
            print("EDIT:", SON_SONUC, flush=True)
            return res
    except Exception as exc:
        err_txt = str(exc)
        if "message is not modified" in err_txt:
            SON_SONUC = "OK_SAME"
            SON_METIN = icerik_karsilastirma
            SON_BASARILI_TS = ts
            return {"ok": True, "same": True}
        SON_SONUC = "ERR: {}".format(exc)
        print("ERR:", exc, flush=True)
        return {"ok": False, "err": err_txt}


def dongu():
    time.sleep(3)
    while True:
        try:
            gonder(zorla=False)
        except Exception as exc:
            print("LOOP ERR:", exc, flush=True)
        time.sleep(60)


class ReusableHTTPServer(HTTPServer):
    allow_reuse_address = True


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        simdi = datetime.now(TZ)
        if self.path == "/force":
            body = str(gonder(zorla=True))
        elif self.path == "/debug":
            body = "GECE={} EKSTRA={} PAKET_362={} SON={} LAST_OK={}".format(
                sorted(GECE_PAKETI),
                sorted(EKSTRA_GECE_PAKETI),
                sorted(aktif_362_hesaplar(simdi)),
                SON_SONUC,
                SON_BASARILI_TS,
            )
        else:
            body = "ALIVE {} {}".format(SON_SONUC, SON_BASARILI_TS)

        raw = body.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def log_message(self, *args):
        return


def main():
    port = int(os.environ.get("PORT", "10000"))
    print("STARTING ON PORT:", port, "GECE:", sorted(GECE_PAKETI), flush=True)
    server = ReusableHTTPServer(("0.0.0.0", port), Handler)
    Thread(target=dongu, daemon=True).start()
    server.serve_forever()


if __name__ == "__main__":
    try:
        main()
    except Exception:
        sys.stderr.write("TRACEBACK:\n" + traceback.format_exc() + "\n")
        sys.stderr.flush()
        raise
