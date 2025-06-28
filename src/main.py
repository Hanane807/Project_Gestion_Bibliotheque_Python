from bibliotheque import Bibliotheque , Livre,Membre
from exception import LivreIndisponnibleError, MembreInexistantError, LivreInexistantError, QuotaEmpruntDepasseError
from visualisation import diagramme_circulaire_genres, histogramme_auteurs, courbe_activite_emprunts

def menu():
    biblio = Bibliotheque()
    biblio.Charger()
    print("Données chargées depuis fichiers.")

    while True:
        print("\n--- Menu ---")
        print("1. Ajouter un livre")
        print("2. Supprimer un livre")
        print("3. Inscrire un membre")
        print("4. Supprimer un membre")
        print("5. Emprunter un livre")
        print("6. Rendre un livre")
        print("7. Afficher tous les livres")
        print("8. Afficher tous les membres")
        print("9. Visualisations statistiques")
        print("10. Sauvegarder et quitter")

        choix = input("Choix : ")

        match choix:
            case '1':
                isbn = input("ISBN : ")
                titre = input("Titre : ")
                auteur = input("Auteur : ")
                annee = input("Année : ")
                genre = input("Genre : ")
                livre = Livre(isbn, titre, auteur, annee, genre)
                print(biblio.Ajouter_Livre(livre))

            case '2':
                isbn = input("ISBN du livre à supprimer : ")
                print(biblio.Supprimer_Livre(isbn))

            case '3':
                id = input("ID membre : ")
                nom = input("Nom : ")
                membre = Membre(id, nom)
                print(biblio.Ajouter_Membre(membre))

            case '4':
                id = input("ID membre à supprimer : ")
                print(biblio.Supprimer_Membre(id))

            case '5':
                id = input("ID membre : ")
                isbn = input("ISBN livre : ")
                try:
                    print(biblio.Emprunter_Livre(id, isbn))
                except (LivreIndisponnibleError, MembreInexistantError, LivreInexistantError, QuotaEmpruntDepasseError) as e:
                    print(f"Erreur : {e}")

            case '6':
                id = input("ID membre : ")
                isbn = input("ISBN livre : ")
                try:
                    print(biblio.Rendre_Livre(isbn, id))
                except (MembreInexistantError, LivreInexistantError) as e:
                    print(f"Erreur : {e}")

            case '7':
                biblio.Afficher_Livres()

            case '8':
                biblio.Afficher_Membres()

            case '9':
                print("1. Diagramme circulaire (genres)")
                print("2. Histogramme (auteurs)")
                print("3. Courbe activité emprunts (30 derniers jours)")
                choix_visu = input("Votre choix : ")
                match choix_visu:
                    case '1':
                        diagramme_circulaire_genres(biblio)
                    case '2':
                        histogramme_auteurs(biblio)
                    case '3':
                        courbe_activite_emprunts()
                    case _:
                        print("Option invalide")

            case '10':
                print(biblio.Sauvegarder())
                break

            case _:
                print("Choix invalide")

if __name__ == "__main__":
    menu()