import random
from pathlib import Path


DATEI = Path("highscore.txt")


def versuchePlus(x):
    return x + 1

def getHighscore():
    if DATEI.exists():
        return int(DATEI.read_text(encoding="utf-8"))
    return None

def randomNumber():
    zahl = random.randint(1, 100)
    return zahl

def mathespiel():
    zahl = randomNumber()
    erraten = False
    retVal = None
    versuchex = 0

    while erraten == False:
        try:
            guess = int(input("Bitte Raten Sie: "))
        except ValueError:
            print("Das war keine zahl ! \n")
            continue

        versuchex = versuchePlus(versuchex)

        if guess <zahl and guess in list(range(1,101)):
            retVal = feedback(-1, guess, versuchex)
        elif guess>zahl and guess in list(range(1,101)): 
            retVal = feedback(0, guess, versuchex)
        elif guess == zahl:
            retVal = feedback(1, guess, versuchex)
            highscore = getHighscore()
            if highscore is None or versuchex < highscore:
                print(feedback(3, None, versuchex))
                saveHighscore(versuchex)
            erraten = True
        else:
            retVal = feedback(2, guess, versuchex)

        print(retVal)

def feedback(x, z, versuchex):
    if x == 0:
        txt = "Die Zahl " + str(z) + " ist zu gross :(\n"
    elif x == -1:
        txt = "Die Zahl " + str(z) + " ist zu klein :(\n"
    elif x == 1:
        txt = "Glückwunsch " + str(z) + " Sie haben gewonnen in " + str(versuchex) + " Versuchen :)\n"
    elif x == 2:
        txt = "Die Zahl muss zwischen 0-100 sein!  :| ?\n"
    elif x == 3:
        txt = "Neuer Highscore!\n" \
        "Der aktuelle Highscore beträgt: " + str(saveHighscore(versuchex)) + " Versuche\n"
    return txt

def saveHighscore(versuchex):
        highscore = getHighscore()
        if versuchex == 100:
            print("highscore")
        if highscore is None or versuchex < highscore:
            DATEI.write_text(str(versuchex), encoding="utf-8")
        return DATEI

def nochmalSpielen():
    weiter = input("Wollen Sie nochmal spielen (j/n): ") =="j"
    if weiter == True:
        ablauf()
    else:
        print("Danke fürs Spielen :)")

def ablauf():
    print("")
    mathespiel()
    nochmalSpielen()

if __name__ == "__main__":
    ablauf()
