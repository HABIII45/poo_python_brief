
from document import Document

# CLASSE MAGAZINE

class Magazine(Document):
    def __init__(self, titre, numero):
        super().__init__(titre)
        self.numero = numero

    def emprunter(self):
        return self._emprunter_interne()

    def retourner(self):
        return self._retourner_interne()

    def __str__(self):
        statut = "Disponible" if self.disponible else "Emprunté"
        return f"Magazine : {self.titre} - N°{self.numero} | {statut}"

