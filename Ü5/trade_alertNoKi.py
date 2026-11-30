from pathlib import Path
import logging
import os
import sqlite3
import json
from dotenv import load_dotenv
from flask import Flask, abort, request
import imaplib
from imaplib import ImapClient
import email

ENV_DATEI = Path(__file__).parent / "tradeview.env"
DB_DATEI = Path(__file__).parent / "alerts.db"


app = Flask('__name__')


# connect to mail server using IMAP
def email_checken():
    mail = imaplib.IMAP4_SSL('imap.gmail.com')
    mail.login('user@example.com', 'password')
    mail.select('inbox')
    status, data = mail.uid('search', None, 'UNSEEN', 'FROM', '"alert@system.de"')
    uids = data[0].split()


def datenbank_anlegen():
    db = sqlite3.connect('alerts.db')
    db.execute('''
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
    ''')
    db.commit()
    db.close()
def datenbank_aktualliesieren():
    import sqlite3

with sqlite3.connect("meine_db.db") as conn:
    cursor = conn.cursor()
    cursor.execute(
        """UPDATE alerts
           SET empfangen_am = ?, quelle = ?, betreff = ?,
               ticker = ?, exchange = ?, preis = ?,
               intervall = ?, zeit = ?, rohdaten =?
           WHERE id = ?""",
        (json)
    )
    conn.commit()   