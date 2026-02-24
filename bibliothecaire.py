# CLASSE BIBLIOTHECAIRE

class Bibliothecaire:
    """
    Gère le catalogue et les utilisateurs.
    """

    def __init__(self):
        self.catalogue = []
        self.liste_utilisateurs = []

    def ajouter_document(self, document):
        self.catalogue.append(document)

    def ajouter_utilisateur(self, utilisateur):
        self.liste_utilisateurs.append(utilisateur)
        print("Utilisateur ajouté avec succès.")

    def rechercher_utilisateur(self, nom):
        for user in self.liste_utilisateurs:
            if user.nom.strip().lower() == nom.strip().lower():
                return user
        return None


    def rechercher_document(self, titre):
        for doc in self.catalogue:
            if doc.titre.strip().lower() == titre.strip().lower():
                return doc
        return None

    def afficher_catalogue(self):
        for doc in self.catalogue:
            print(doc)
