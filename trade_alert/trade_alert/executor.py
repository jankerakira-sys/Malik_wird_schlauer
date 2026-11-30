import datetime
from pathlib import Path
from logger import Logger
from dbConnector import DBConnector
from parser import Parser
from auswahl import Auswahl
from http_server import HttpServer
import threading



class Executor:

    def parsen(self, str):
        parsen = Parser()
        item = parsen.laden(str)
        liste = parsen.liste_erstellen(item)
        self.geparst_in_db(liste)

    def geparst_in_db(self, liste):
        name = DBConnector(DB_DATEI = Path(__file__).parent / "alerts.db")
        isSuccess = name.insert_info(liste)
        if isSuccess != True:
            self.logger.logging(isSuccess)


    def server_starten(self):
        logger = Logger()
        logger.logging("server start")


        http = HttpServer(ex = self, logger=logger)
        server = threading.Thread(target=http.setupFlask, daemon=False)
        server.start()
       # http.setupFlask() #EXEXUTOR
        
        CURL_BEFEHL = r"""curl -X POST http://127.0.0.1:5000/alert \
        -H "Content-Type: application/json" \
        -d '{"date": datetime.datetime.now(), "message": "Test-Alert"}'"""
        logger.logging("server started")

    def json_parsen(self, json_dic):
        self.parsen(json_dic)

    def kommandos(self):
        auswählen = Auswahl()
        auswählen.choosing()


        #start()
        #handleJSON()

