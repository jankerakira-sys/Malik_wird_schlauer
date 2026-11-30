from requests import request
import json
from json import jsonify
from flask import Flask
import logging
from dataclasses import dataclass
from pathlib import Path
import sqlite3
import datetime

app = Flask("__name__")


class Logger:
    parameter = None 

    def __new__(cls):
        if cls.parameter is None:
            cls.parameter = super().__new__(cls)
        return cls.parameter

    def logging(self, objekt):
        try:
            logging.debug('kein fehler')
            logging.debug('Der value von Objekt ist: ',objekt)

        except Exception as e:
            logging.debug(f"Fehler aufgetreten: {e}")

@dataclass
class TradeItem:
    id: int 
    tradePrice: float
    date: float

    def __init__(self, id: int, tradePrice: float, date: float):
        self.id = id 
        self.tradePrice = tradePrice
        self.date = date
        list=[id, tradePrice, date]
        self.list = list

        
class DBConnector:
    DB_DATEI = Path(__file__).parent / "alerts.db"
    neu = not DB_DATEI.exists() 
    def __init__(self, DB_DATEI):
        self.DB_DATEI = DB_DATEI
    
    
    def speichern_ausgeben(self):
        try:
            with sqlite3.connect(self.DB_DATEI) as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS alerts (
                        id            INTEGER PRIMARY KEY,
                        tradePrice   REAL,
                        date        FLOAT
                    )
                """)
                conn.commit()
                for row in cursor.fetchall():
                    Logger.logging(row)
        except sqlite3.Error as e:
            Logger.logging(e)


    def insert_info(self, list):
      with sqlite3.connect(self.DB_DATEI) as conn:
            cursor = conn.cursor()

            try:
                cursor.execute("INSERT INTO alerts (id, tradePrice, date) VALUES (?, ?, ?)", (list[0], list[1], list[2]))
                self.speichern_ausgeben()
                for row in cursor.fetchall():
                    Logger.logging(row)
            except sqlite3.Error as e:
                        Logger.logging(e)


class Parser:
    def laden(self, json):
        TradeItem(json.id, json.preis, json.zeit)
        self.objekt_erstellen()

    def objekt_erstellen(self):
        list = [self.id, self.tradePrice, self.date]
        DBConnector.insert_info(list)

class HTTP:
    app = Flask("__name__")
    def setupFlask():
        app.run(debug=True)

    @app.get('/alert')
    def get():
        if request.method == 'POST':
            http = request.get_json(silent=True)
            if http is None: 
                Logger.logging(http)
            else:
                Logger.logging(http)
                if http.date == datetime.datetime.now():
                    http.date.isoformat()
                    Parser.laden(http)
                return jsonify(http)

if __name__ == "__main__":
    test1 = HTTP()
    test1.setupFlask