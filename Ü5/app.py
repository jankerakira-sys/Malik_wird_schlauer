from flask import Flask, request, jsonify
import datetime
import logging

app = Flask(__name__)
    
@app.get("/")
def hello_server():
    txt = "Hallo vom Praktikums-Server"
    print(txt)

@app.get("/status")
def status():
    zeit_aktuell = datetime.datetime.now()
    zeit_aktuell.isoformat()
    dic= {"status": "ok", "zeit": zeit_aktuell}
    jsonify(dic)
    print(dic)
    return dic

@app.get("/hallo/<name>")
def hello_user(name):
    txt = "Hallo"
    print('Hallo', name)    
    return txt + f'Name :{name}'

@app.route('/webhook', methods=['POST'])
def route():
    if request.method == 'POST':
        http = request.get_json(silent=True)
        if http is None: 
            return {'Fehler': 'ungültiges json'}, 400
        else:
            logging.debug('kein fehler')
            return jsonify(http)

def setupLogging():
    logging.basicConfig(
        #filename='app.log',
        #filemode='w',
        level=logging.DEBUG,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        encoding='utf-8'
     )
    logging.debug('Yikes')

def setupFlask():
    app.run(debug=True)
    logging.debug('Server started')

def setup():
    setupLogging()
    setupFlask()

if __name__ == "__main__":
    setup()