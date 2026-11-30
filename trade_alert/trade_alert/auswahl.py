
import datetime
from pathlib import Path
from logger import Logger
from dbConnector import DBConnector
import json


class Auswahl:

    def __init__(self, logg= Logger()):
         self.logg = logg
        
    def choosing(self):
        self.logg.logging('Sie habemn folgende Möglichkeiten: \n'
        '1- Selbstständig alert hinzufügen \n'
        '2- Alert mit HTTP abfragen \n'
        '3- alert aus der Datenbank löschen')
        chose = int(input('Nummer eingeben von gewünschter Funktion: '))
        if chose ==1: 
            self.selbstständig()
        elif chose == 2:
            self.http_alert
        elif chose == 3:
            self.db_obj_delete()
        else:
            self.logg.logging()
            self.choosing()

            
    def selbstständig(self):
            from executor import Executor
            preis = float(input("Aktuellen Preis vom trade angeben: (. statt , )"))
            execute = Executor()
            data = {
                "preis": preis,
                "zeit": datetime.datetime.now().isoformat()
            }
            json_str = json.dumps(data)
            execute.parsen(json_str)
                
    def http_alert():          
        from executor import Executor
        execute = Executor()
        execute.server_starten()
        print("")

    def db_obj_delete():        
        name = DBConnector(DB_DATEI = Path(__file__).parent / "alerts.db")
        name.delete()