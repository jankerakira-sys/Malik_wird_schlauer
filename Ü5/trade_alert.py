# pip install flask python-dotenv
import email
import html as html_mod
import imaplib
import json
import logging
import os
import re
import sqlite3
import threading
import time
from pathlib import Path
from dotenv import load_dotenv
from flask import Flask, abort, request

# ---------------------------------------------------------------------------
# Einstellungen
# ---------------------------------------------------------------------------
ENV_DATEI = Path(__file__).parent / "tradeview.env"
DB_DATEI = Path(__file__).parent / "alerts.db"
load_dotenv(ENV_DATEI, override=True)
app = Flask(__name__)


if not os.getenv("SMTP_USER") or not os.getenv("SMTP_PASS"):
    raise SystemExit(f"SMTP_USER oder SMTP_PASS fehlt in {ENV_DATEI}")

IMAP_SERVER = "imap.gmail.com"
MAIL_INTERVALL = 10                  # Sekunden zwischen zwei Postfach-Abfragen
WEBHOOK_AKTIV = False                # auf True setzen, wenn du Webhooks nutzen willst
WEBHOOK_PORT = 5001                  # 5000 ist auf dem Mac durch AirPlay belegt
SECRET = "mein_geheimes_token"       # muss auch in der Alert-Nachricht stehen

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(threadName)s] %(levelname)s: %(message)s",
)
log = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# Datenbank
# ---------------------------------------------------------------------------
def datenbank_anlegen():
    neu = not DB_DATEI.exists()          # VOR connect prüfen, connect legt die Datei an
    try:
        with sqlite3.connect(DB_DATEI) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS alerts (
                    id            INTEGER PRIMARY KEY,
                    empfangen_am  TEXT DEFAULT CURRENT_TIMESTAMP,
                    quelle        TEXT NOT NULL,
                    betreff       TEXT,
                    ticker        TEXT,
                    exchange      TEXT,
                    preis         REAL,
                    intervall     TEXT,
                    zeit          TEXT,
                    rohdaten      TEXT
                )
            """)
            conn.commit()
        if neu:
            log.info("Neue Datenbank angelegt: %s", DB_DATEI)
        else:
            log.info("Vorhandene Datenbank geöffnet: %s", DB_DATEI)
    except sqlite3.Error as e:
        log.error("Fehler beim Anlegen der Datenbank: %s", e)
        raise SystemExit(1)


# ---------------------------------------------------------------------------
# Gemeinsame Verarbeitung - egal ob Alert per Mail oder per Webhook kommt
# ---------------------------------------------------------------------------
def verarbeite(daten, quelle):
    # Hier kommt im nächsten Schritt das Speichern in die Datenbank hin
    log.info("Alert empfangen (%s): %s", quelle, daten)


# ---------------------------------------------------------------------------
# Teil 1: E-Mail-Alerts per IMAP abholen
# ---------------------------------------------------------------------------
def mail_text(msg):
    """Holt den Text aus einer Mail - nimmt Klartext, sonst HTML ohne Tags."""
    text, html = "", ""
    for teil in msg.walk():
        typ = teil.get_content_type()
        inhalt = teil.get_payload(decode=True)
        if not inhalt:
            continue
        if typ == "text/plain" and not text:
            text = inhalt.decode(errors="ignore")
        elif typ == "text/html" and not html:
            html = inhalt.decode(errors="ignore")
    if not text and html:
        text = html_mod.unescape(re.sub(r"<[^>]+>", " ", html))
    return text


def neue_alerts():
    with imaplib.IMAP4_SSL(IMAP_SERVER) as m:
        m.login(os.getenv("SMTP_USER"), os.getenv("SMTP_PASS"))
        m.select("INBOX")
        _, ids = m.search(None, '(UNSEEN FROM "noreply@tradingview.com")')
        for i in ids[0].split():
            _, data = m.fetch(i, "(RFC822)")   # markiert die Mail als gelesen
            msg = email.message_from_bytes(data[0][1])
            yield msg["Subject"], mail_text(msg)


def mail_schleife():
    log.info("Mail-Abfrage gestartet (alle %s s)", MAIL_INTERVALL)
    while True:
        try:
            for betreff, text in neue_alerts():
                try:
                    start, ende = text.index("{"), text.rindex("}") + 1
                    daten = json.loads(text[start:ende])
                except ValueError:             # kein JSON -> kein Alert (z. B. Newsletter)
                    log.info("Übersprungen (kein Alert): %s", betreff)
                    continue
                log.info("Mail-Alert: %s", betreff)
                verarbeite(daten, "mail")
        except Exception:
            # z. B. Internet weg oder Login-Fehler: loggen und weitermachen
            log.exception("Fehler beim Abrufen der Mails")
        time.sleep(MAIL_INTERVALL)


# ---------------------------------------------------------------------------
# Start
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    datenbank_anlegen()
    if WEBHOOK_AKTIV:
        threading.Thread(target=mail_schleife, name="Mail", daemon=True).start()
        app.run(host="0.0.0.0", port=WEBHOOK_PORT)   # kein debug=True!
    else:
        mail_schleife()