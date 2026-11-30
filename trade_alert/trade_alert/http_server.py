from flask import Flask, request
from flask import jsonify   
from datetime import datetime
from logger import Logger
from executor import Executor


server = Flask("__name__")

class HttpServer:

    def __init__(self, ex, logger = Logger()):
        self.ex = ex
        self.logger = logger
        
    def setupFlask(self):
        server.run(debug=True, use_reloader = False)

    @server.route('/alert', methods = ["POST"])
    def alert():
        if request.method == 'POST':
            json_dic = request.get_json(silent=True)
            json_str = str(json_dic)
            logg = Logger()
            logg.logging(json_str)

            #json = HttpServer()
            #json.handle_json(json_dic)
            return {"status": "ok"}, 200

    def handle_json(self, json_dic):
        if json_dic is None: 
            self.logger.logging("empty data")
        else:
            self.logger.logging(json_dic)
            self.logger.logging("test")
            self.ex.json_parsen(json_dic)

