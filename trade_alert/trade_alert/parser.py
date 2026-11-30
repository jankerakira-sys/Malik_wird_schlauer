from tradeItem import TradeItem
import json

class Parser:
    def laden(self, dict):
        item = TradeItem(float(dict['preis']), dict['zeit'])
        return item

    def liste_erstellen(self, item):
        liste = [item.preis, item.zeit]
        return liste