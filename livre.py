from document import Document

# CLASSE LIVRE

class Livre(Document):
    def __init__(self, titre, auteur):
        super().__init__(titre)
        self.auteur = auteur

    def emprunter(self):
        return self._emprunter_interne()

    def retourner(self):
        return self._retourner_interne()

    def __str__(self):
        statut = "Disponible" if self.disponible else "Emprunté"
        return f"Livre : {self.titre} - {self.auteur} | {statut}"

