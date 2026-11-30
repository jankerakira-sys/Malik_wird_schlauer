import pathlib
import os
import shutil
import sys 
from pathlib import Path


class Sort:

    ROOT = Path(__file__).resolve().parent
    
    def __init__(self, ordner="", dictionary = {}, dateien = Path('Testordner')):
        self.dateien = dateien
        self.ordner = ordner
        self.dictionary = dictionary
        .
    dictionary = {
            "Bilder": [".jpg", ".png", ".gif"],
            "Tabellen": [".xlsx", ".csv"],
            "Dokumente": [".docx", ".pdf", ".txt"],
            "Sonstiges": [".mtn"]
        }

    def ordner_erstellen(self):
        Path(self.ordner).mkdir(exist_ok=True)  

    def path(self):
        self.ordner_erstellen()
        for path_file in self.ROOT.iterdir():
            if path_file.is_file():# Check if it's a file
                print(path_file)
                self.zuordnen(path_file)
        
        self.file = path_file
        paf = Path(self.ordner) / self.file       
        # paf = Path(self.ordner) / file # Path('') / 
        print(paf.parent)
        print(paf.suffix)
        self.paf = paf
        return Path(self.ordner), paf

    def zuordnen(self, file: Path):
        if file.suffix in self.dictionary["Bilder"]:
            path_file = file
            bilder_path = path_file.parent
            bilder_path = bilder_path / "Bilder"
            bilder_path.mkdir(exist_ok=True)
            print("found: " , bilder_path)
          #  Path(Path(self.ordner) / "Bilder" / file).mkdir(exist_ok=True)
            #touch.parent.mkdir(exist_ok=True)
 #          touch.parent.mkdir(exist_ok=True) = Path(self.ordner) / "Bilder" 
            #Path(self.ordner) / "Bilder".mkdir(parents=True, exist_ok=True)
           # self.bewegen("Bilder")
            self.bewegung(file.name, bilder_path)
            
            
#         elif file.suffix in self.dictionary["Tabellen"]:
#             Path(Path(self.ordner) / "Tabellen" / file).mkdir(exist_ok=True)
#             #touch.parent.mkdir(exist_ok=True)
# #           touch.parent.mkdir(exist_ok=True) = Path(self.ordner) / "Tabellen" 
#             #Path(self.ordner) / "Tabellen".mkdir(parents=True, exist_ok=True)
#             self.bewegen("Tabellen")
#             self.bewegung(file, "Tabellen")
            
            

#         elif file.suffix in self.dictionary["Dokumente"]:
#             Path(Path(self.ordner) / "Dokumente" / file).mkdir(exist_ok=True)
#             #touch.parent.mkdir(exist_ok=True) = Path(self.ordner) / "Dokumente" 
#             #Path(self.ordner) / "Dokumente".mkdir(parents=True, exist_ok=True)
#             #touch.parent.mkdir(exist_ok=True)
#             self.bewegen("Dokumente")
#             self.bewegung(file, Path("Dokumente"))
            
            

    #     elif file.suffix in self.dictionary["Sonstiges"]:
    # #        touch.parent.mkdir(exist_ok=True) = Path(self.ordner) / "Sonstiges" 
    #         #Path(self.ordner) / "Sonstiges".mkdir(parents=True, exist_ok=True)
    #         Path(Path(self.ordner) / "Sonstiges" / file).mkdir(exist_ok=True)
    #         #touch.parent.mkdir(exist_ok=True)
    #         self.bewegen(Path("Sonstiges"))
    #         self.bewegung(file, Path("Sonstiges"))
              
    def bewegung(self, vonwo: str, wohin: Path):
        startpfad = self.ROOT / vonwo

        zielpfad = vonwo / wohin
        if not zielpfad.exists():
            shutil.move(startpfad, wohin)
            print("Datei verschoben.")
        else:
            print("Date exestiert bereits. Übersprungen.")

    def bewegen(self, ziel):
        zielpfad = Path(self.ordner) / ziel
        if not zielpfad.exists():
            shutil.move(ziel, self.ordner) 
            print(shutil)
        else:
            print("Date exestiert bereits. Übersprungen.")
o1 = Sort("Testordner")
o1.path()


def main():
    # -- vorberietung --
    # testordner erstellen (generisch --> filepath + NAME)
    # sortiert ordner erstellen
    # 10 testdateien im testordner erstellen
    # sortierer erstellen

    # -- ausfuehrung -- 
    # sortierer liest die 10 testdateien ein (vom testordner)
    # sortierer liest liste mit testdateien ein (global)
    # sortierer vergleicht die testdateien mit der liste (tabelle?, Bild?...)
    # verwende generische funktion um sub-order (tabelle, bilder) zu erstellen
    # verwende generische funktion um die datei in die order zu schreiben (generisch --> filepath + NAME)

# if __name__ = __main__:
#     main()