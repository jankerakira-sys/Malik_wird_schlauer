import requests

URL = "https://api.open-meteo.com/v1/forecast"


def stadt(auswählen):
    if auswählen == True:
        auswahl =input("Bitte geben Sie den Namen der Stadt ein: ")
        print("\n")
    else:
        auswahl = "Keine Stadt ausgewählt"
    koordinaten(auswahl)


def koordinaten(auswahl):
    latandlong = f"https://geocoding-api.open-meteo.com/v1/search?name={auswahl}&count=1"
    latandlong_response = requests.get(latandlong)
    lokaliesierung(latandlong_response, auswahl)

def lokaliesierung(latandlong_response,auswahl):
    if latandlong_response.status_code == 200:
        latAndlong_data = latandlong_response.json()

    try:
        if latAndlong_data['results']:
            latandlong_data = latandlong_response.json()
            latitude = latandlong_data['results'][0]['latitude']
            longitude = latandlong_data['results'][0]['longitude']
            print(f"Die Koordinaten von {auswahl} sind: Latitude: {latitude}, Longitude: {longitude} \n")
            get_wetter(latitude, longitude, auswahl)

    except KeyError:
        print(f"Keine Ergebnisse für die Stadt '{auswahl}' gefunden.")
        stadt(auswählen=True)
        


def get_wetter(latitude, longitude, auswahl):
    response = requests.get(URL, params={

        "timezone": "auto",
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,windspeed_10m",
    },timeout=10
    )
    wetter_ausgeben(response, auswahl)

def wetter_ausgeben(wetter_response,auswahl):
    if wetter_response.status_code >= 200 and wetter_response.status_code < 300:
        wetter_data = wetter_response.json()
        print(f"Die Temperatur in {auswahl} beträgt: {wetter_data['current']['temperature_2m']}°C")
        print(f"Die Windgeschwindigkeit in {auswahl} beträgt: {wetter_data['current']['windspeed_10m']} km/h\n")
        repeat = input("Möchten Sie eine weitere Stadt abfragen? (ja/nein): ")
        if repeat.lower() == "ja":
            stadt(auswählen=True)
        else:
            print("Programm beendet.")


    else:
        print("Fehler beim Abrufen der Daten")


if __name__ == "__main__":
    stadt(auswählen=True)

