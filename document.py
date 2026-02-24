from abc import ABC, abstractmethod
from datetime import datetime


class Document(ABC):
    """
    Classe abstraite représentant un document générique.
    Elle définit le 1comportement commun à tous les documents.
    """

    def __init__(self, titre):
        self.titre = titre
        self._disponible = True          # Protégé 
        self._date_emprunt = None

    @property
    def disponible(self):
        return self._disponible

    @property
    def date_emprunt(self):
        return self._date_emprunt

    def _emprunter_interne(self):
        """
        Méthode interne sécurisée pour gérer l'emprunt.
        """
        if not self._disponible:
            return False

        self._disponible = False
        self._date_emprunt = datetime.now()
        return True

    def _retourner_interne(self):
        """
        Méthode interne sécurisée pour gérer le retour.
        """
        if self._disponible:
            return False

        self._disponible = True
        self._date_emprunt = None
        return True

    @abstractmethod
    def emprunter(self):
        pass

    @abstractmethod
    def retourner(self):
        pass

    @abstractmethod
    def __str__(self):
        pass
