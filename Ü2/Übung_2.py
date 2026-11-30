from pathlib import Path
import os
import shutil
import sys 

class Sort:

    # dictionary = {}
    # datei = str("")
    # ordner = str("")
    
    def __init__(self, datei="", ordner="", dictionary = {}):
        self.datei = datei
        self.ordner = ordner
        self.dictionary = dictionary
        self.dictionary = {
            "Bilder": [".jpg", ".png", ".gif"],
            "Tabellen": [".xlsx", ".csv"],
            "Dokumente": [".docx", ".pdf", ".txt"],
            "Sonstiges": [".mtn"]
        }

    def ordner_erstellen(self):
        Path(self.ordner).mkdir(exist_ok=True)  

    def path(self):
        self.ordner_erstellen()
        paf = Path(self.ordner) / self.datei # Path('') / 
        print(paf.parent)
        print(paf.suffix)
        self.paf = paf
        self.zuordnen()
        return Path(self.ordner), paf

    def zuordnen(self):
        if self.paf.suffix in self.dictionary["Bilder"]:
            touch = Path(self.ordner) / "Bilder" / self.datei
            touch.parent.mkdir(exist_ok=True)
            self.bewegen()
            
        elif self.paf.suffix in self.dictionary["Tabellen"]:
            touch = Path(self.ordner) / "Tabellen" / self.datei
            touch.parent.mkdir(exist_ok=True)
            self.bewegen()

        elif self.datei.suffix in self.dictionary["Dokumente"]:
            touch = Path(self.ordner) / "Dokumente" / self.datei
            touch.parent.mkdir(exist_ok=True)
            self.bewegen()

        elif self.datei.suffix in self.dictionary["Sonstiges"]:
            touch = Path(self.ordner) / "Sonstiges" / self.datei
            touch.parent.mkdir(exist_ok=True)
            self.bewegen()

    def bewegen(self):
        shutil.move(self.datei, self.ordner) 

zuordnen = Sort("bild.jpg", "Testumgebung")
zuordnen.path()
