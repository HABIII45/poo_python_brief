from bibliothecaire import Bibliothecaire
from livre import Livre
from magazine import Magazine
from utilisateur import Utilisateur

# MENU PRINCIPAL

class Menu:

    def __init__(self):
        self.biblio = Bibliothecaire()

    def lancer(self):

        while True:
            print("\n===== MENU =====")
            print("1. Ajouter Livre")
            print("2. Ajouter Magazine")
            print("3. Ajouter Utilisateur")
            print("4. Emprunter")
            print("5. Retourner")
            print("6. Afficher Catalogue")
            print("7. Afficher emprunts utilisateur")
            print("0. Quitter")

            choix = input("Choix : ")

            match choix:

                case "1":
                    titre = input("Titre : ")
                    auteur = input("Auteur : ")
                    self.biblio.ajouter_document(Livre(titre, auteur))

                case "2":
                    titre = input("Titre : ")
                    numero = input("Numéro : ")
                    self.biblio.ajouter_document(Magazine(titre, numero))

                case "3":
                    prenom = input("Prénom : ")
                    nom = input("Nom : ")
                    self.biblio.ajouter_utilisateur(Utilisateur(prenom, nom))

                case "4":
                    nom = input("Nom utilisateur : ")
                    titre = input("Titre document : ")

                    user = self.biblio.rechercher_utilisateur(nom)
                    doc = self.biblio.rechercher_document(titre)

                    if user and doc:
                        user.emprunter_doc(doc)
                    else:
                        print("Utilisateur ou document introuvable.")

                case "5":
                    nom = input("Nom utilisateur : ")
                    titre = input("Titre document : ")

                    user = self.biblio.rechercher_utilisateur(nom)
                    doc = self.biblio.rechercher_document(titre)

                    if user and doc:
                        user.retourner_doc(doc)
                    else:
                        print("Utilisateur ou document introuvable.")

                case "6":
                    self.biblio.afficher_catalogue()

                case "7":
                    nom = input("Nom utilisateur : ")
                    user = self.biblio.rechercher_utilisateur(nom)
                    if user:
                        user.afficher_emprunts()
                    else:
                        print("Utilisateur introuvable.")

                case "0":
                    print("Au revoir.")
                    break

                case _:
                    print("Choix invalide.")


# EXECUTION

if __name__ == "__main__":
    app = Menu()
    app.lancer()