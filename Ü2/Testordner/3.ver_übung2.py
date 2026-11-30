from pathlib import Path
import shutil
import os


ROOT = Path(__file__).resolve().parent
dictionary = {
            "Bilder": [".jpg", ".png", ".gif"],
            "Tabellen": [".xlsx", ".csv"],
            "Dokumente": [".docx", ".pdf", ".txt"],
            "Sonstiges": [".mtn", ".zip", ".rar", ".exe", ".bat", ".dll", ".iso", ".mp3", ".mp4", ".avi", ".mov", ".wmv", ".flv", ".mkv"]
        }

def main():
    ordner: Path = testordner_erstellen()
    testdateien_erstellen("bild.png", ordner)
    listeLesen(ordner)



def testordner_erstellen():
    ordnerName = "Zielordner"
    erstellungspfad =Path(ROOT) / ordnerName
    erstellungspfad.mkdir(exist_ok=True)
    print("Pfad vorhanden: ", erstellungspfad)
    return erstellungspfad


def sortierOrdner_erstellen(in_welchem, ordnername):
    ordnerName = ordnername
    erstellungspfad = Path(ROOT) / Path(in_welchem) / ordnerName
    erstellungspfad.mkdir(exist_ok=True)
    print("Der Ordner : ", ordnerName, "wurde erstellt")


def testdateien_erstellen(nameTdatei, ordner):
    touch = Path(ROOT)/ ordner / nameTdatei
    touch.touch()
    weiter = input("Noch eine Datei (ja/nein): ")
    if weiter == "ja":
        nameTdatei = input("Name der Datei: ")
        testdateien_erstellen(nameTdatei, ordner)


def listeLesen(in_welchem):
    listeB = dictionary["Bilder"]
    listeT = dictionary["Tabellen"]
    listeD = dictionary["Dokumente"]
    listeS = dictionary["Sonstiges"]
    for item in  in_welchem.iterdir():
        if not item.is_file():
            continue

        print("Datei gefunden: ", item.name)
        #[".jpg", ".png", ".gif"]
        for suffix in listeB:
            print("Suffix: ", suffix)
            if item.suffix.lower() == suffix.lower():
                sortierer(item, "Bilder", in_welchem)   
                print("Datei", item.name, "ist ein Bild")
                break

        for suffix in listeT:
            print("Suffix: ", suffix)
            if item.suffix.lower() == suffix.lower():
                sortierer(item, "Tabellen", in_welchem)   
                print("Datei", item.name, "ist eine Tabelle")
                break

        for suffix in listeD:
            print("Suffix: ", suffix)
            if item.suffix.lower() == suffix.lower():
                sortierer(item, "Dokumente", in_welchem)   
                print("Datei", item.name, "ist ein Dokument")
                break

        for suffix in listeS:
            print("Suffix: ", suffix)
            if item.suffix.lower() == suffix.lower():
                sortierer(item, "Sonstiges", in_welchem)   
                print("Datei", item.name, "ist sonstiges")
                break


def sortierer(nameTdatei,unterordner , in_welchem):
    sortierOrdner_erstellen(in_welchem, unterordner)
    erstellungspfad = Path(ROOT) / Path(in_welchem) / unterordner
    erstellungspfad.mkdir(exist_ok=True)
    endpfad = erstellungspfad / nameTdatei.name
    try:
        shutil.move(nameTdatei, endpfad)
    except shutil.Error:
        pass 


if __name__ == "__main__":
    main()