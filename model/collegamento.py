from model.filiale import Filiale


class Collegamento:
    def __init__(self, filiale_origine:Filiale, filiale_destinazione:Filiale, importo:float):
        self.filiale_origine = filiale_origine
        self.filiale_destinazione = filiale_destinazione
        self.importo = importo
