# CLASSE UTILISATEUR

class Utilisateur:
    """
    Représente un utilisateur pouvant emprunter des documents.
    """

    def __init__(self, prenom, nom):
        self.prenom = prenom
        self.nom = nom
        self.liste_doc = []

    def emprunter_doc(self, doc):
        if doc.emprunter():
            self.liste_doc.append(doc)
            print(f"{self.prenom} {self.nom} a emprunté '{doc.titre}'")
        else:
            print("Document non disponible.")

    def retourner_doc(self, doc):
        if doc in self.liste_doc:
            if doc.retourner():
                self.liste_doc.remove(doc)
                print(f"{self.prenom} {self.nom} a retourné '{doc.titre}'")
        else:
            print("Ce document n'est pas dans votre liste.")

    def afficher_emprunts(self):
        if not self.liste_doc:
            print("Aucun document emprunté.")
        else:
            for doc in self.liste_doc:
                print("-", doc.titre)

