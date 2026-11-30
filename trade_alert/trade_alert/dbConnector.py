from logger import Logger
from pathlib import Path
import sqlite3
loggerDB = Logger()

class DBConnector:
    DB_DATEI = Path(__file__).parent / "alerts.db"
    neu = not DB_DATEI.exists() 
    def __init__(self, DB_DATEI):
        self.DB_DATEI = DB_DATEI
        self.save()
    
    def save(self):
        try:
            with sqlite3.connect(self.DB_DATEI) as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS alerts (
                        id            INTEGER PRIMARY KEY,
                        tradePrice   REAL,
                        date        TEXT
                    )
                """)
                conn.commit()
        except sqlite3.Error as e:
            loggerDB.logging(e)


    def insert_info(self, list):
      with sqlite3.connect(self.DB_DATEI) as conn:
            cursor = conn.cursor()

            try:
                cursor.execute("INSERT INTO alerts (tradePrice, date) VALUES (?, ?)", (list[0], list[1]))
                conn.commit()
                self.show()
                for row in cursor.fetchall():
                    print(row)
                    str_row = str(row)
                    loggerDB.logging(str_row)
                
            except sqlite3.Error as e:
                print(f"SQL-Fehler: {e}")



    def show(self):
        with sqlite3.connect(self.DB_DATEI) as conn:
            for row in conn.execute("SELECT * FROM alerts"):
                print(row)

    def delete(self):
        with sqlite3.connect(self.DB_DATEI) as conn:
            cursor = conn.cursor()
            while True:
                chosen = input("Which trade (id) would you like to delete?: ").strip()
                if not chosen.isdigit():
                    print("Please enter a numeric id.")
                    continue
                cursor.execute("DELETE FROM alerts WHERE id = ?", (int(chosen),))
                if cursor.rowcount == 0:
                    print(f"No trade with id {chosen} found.")
                else:
                    print(f"Trade {chosen} deleted.")
                if input("Do you want to delete more trades (yes/no)? ").strip().lower() != "yes":
                    break
            conn.commit() 
        self.show()