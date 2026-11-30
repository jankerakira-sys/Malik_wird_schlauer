from flask import Flask, request, jsonify
import datetime
import logging
from logging import log
from pathlib import Path
import sqlite3
import json

app = Flask(__name__)
DB_DATEI = Path(__file__).parent / "alerts.db"


@app.route('/webhook', methods=['POST'])
def route():
    if request.method == 'POST':
        http = request.get_json(silent=True)
        if http is None: 
            return {'Fehler': 'ungültiges json'}
        else:
            logging.debug('kein fehler')

            return jsonify(http)


@app.get('/datenbank')
def datenbank():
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
                    rohdaten      TEXT,
                    trade_id     INTEGER,
                    trade         TEXT,
                    trade_zeit    TEXT,
                    trade_preis   REAL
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


@app.route("/aktuallisierung", methods=['POST'])
def db_reload():
    http = request.get_json(silent=True)

    with sqlite3.connect("meine_db.db") as conn:
        cursor = conn.cursor()
        cursor.execute(
            """UPDATE alerts
            SET empfangen_am = ?, quelle = ?, betreff = ?,
                ticker = ?, exchange = ?, preis = ?,
                intervall = ?, zeit = ?, rohdaten =?
            WHERE id = ?""",
            (http)
        )
        conn.commit()   


@app.get('/trade_ja')
def trade_ja():
    conn.row_factory = sqlite3.Row  # ← das ist der Trick
    row = cursor.fetchone()
    trade_id = row["id"]
    trade ='ja'
    trade_zeit = row["zeit"]
    trade_preis = row["preis"]
    with sqlite3.connect("meine_db.db") as conn:
        cursor = conn.cursor()
        cursor.execute(
            """UPDATE alerts
            SET    trade_id = ?, trade =?, trade_zeit = ?, trade_preis =?
            WHERE id = ?""",
            (trade_id, trade, trade_zeit, trade_preis)
        )
        conn.commit()   


@app.get('/trade_nein')
def trade_nein():
    conn.row_factory = sqlite3.Row  # ← das ist der Trick
    trade ='nein'
    with sqlite3.connect("meine_db.db") as conn:
        cursor = conn.cursor()
        cursor.execute(
            """UPDATE alerts
            SET    trade_id = ?, trade =?, trade_zeit = ?, trade_preis =?
            WHERE id = ?""",
            (trade)
        )
        conn.commit()