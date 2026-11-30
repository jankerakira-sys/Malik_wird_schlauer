from dataclasses import dataclass


@dataclass
class TradeItem:
    preis: float
    zeit: float

    def __init__(self, preis: float, zeit: float):
        self.preis = preis
        self.zeit = zeit
