from exception import MembreInexistantError, LivreIndisponnibleError, LivreInexistantError, QuotaEmpruntDepasseError
import os
import csv
import datetime

class Livre:
    def __init__(self, ISBN, titre, auteur, annee, genre):
        self.ISBN = ISBN
        self.titre = titre
        self.auteur = auteur
        self.annee = annee
        self.genre = genre
        self.status = True
class Membre:
    def __init__(self, ID, nom):
        self.ID = ID
        self.nom = nom
        self.livres_empruntes = []

class Bibliotheque:
    def __init__(self):
        self.Livres = []
        self.Membres = []


    def Ajouter_Livre(self, livre: 'Livre'):
        for i in self.Livres:
            if i.ISBN == livre.ISBN:
                return f"Ce livre est déjà ajouté"
        self.Livres.append(livre)
        return f"Le livre {livre.titre} est ajouté avec succès"

    def Ajouter_Membre(self, membre: 'Membre'):
        for i in self.Membres:
            if i.ID == membre.ID:
                return f"{membre.nom} est déjà dans la liste"
        self.Membres.append(membre)
        return f"Membre ajouté avec succès"



    def Supprimer_Livre(self, isbn: str):
        for livre in self.Livres:
            if livre.ISBN == isbn:
                self.Livres.remove(livre)
                return f"Le livre {livre.titre} est supprimé"
        return f"Le livre avec ISBN {isbn} n'existe pas dans la liste"

    def Supprimer_Membre(self, id: str):
        for membre in self.Membres:
            if membre.ID == id:
                self.Membres.remove(membre)
                return f"Membre {membre.nom} ({membre.ID}) supprimé avec succès"
        return f"Le membre avec ID {id} n'existe pas dans la liste"

    def Emprunter_Livre(self, id, isbn):
        membre = next((m for m in self.Membres if m.ID == id), None)
        if membre is None:
            raise MembreInexistantError()

        livre = next((l for l in self.Livres if l.ISBN == isbn), None)
        if livre is None:
            raise LivreInexistantError()

        if not livre.status:
            raise LivreIndisponnibleError()

        if len(membre.livres_empruntes) >= 5:
            raise QuotaEmpruntDepasseError()

        livre.status = False
        membre.livres_empruntes.append(livre)
        self.Enregistrer_Historique(id, isbn, "emprunt")
        return f"{membre.nom} a emprunté le livre {livre.titre}"

    def Rendre_Livre(self, isbn, id):
        membre = next((m for m in self.Membres if m.ID == id), None)
        if membre is None:
            raise MembreInexistantError()

        livre = next((l for l in self.Livres if l.ISBN == isbn), None)
        if livre is None:
            raise LivreInexistantError()

        if livre not in membre.livres_empruntes:
            return f"{membre.nom} n'a pas emprunté ce livre."

        livre.status = True
        membre.livres_empruntes.remove(livre)
        self.Enregistrer_Historique(id, isbn, "retour")
        return f"{membre.nom} a rendu le livre {livre.titre}"


    def Afficher_Livres(self):
        if not self.Livres:
            print("Aucun livre enregistré")
            return
        print("Liste des livres :")
        for L in self.Livres:
            status = "Disponible" if L.status else "Emprunté"
            print(f"ISBN : {L.ISBN} | Titre : {L.titre} | Statut : {status}")

    def Afficher_Membres(self):
        if not self.Membres:
            print("Aucun membre enregistré")
            return
        print("Liste des membres :")
        for M in self.Membres:
            print(f"ID : {M.ID} | Nom : {M.nom}")


    def Sauvegarder(self):
        #os.makedirs("data", exist_ok=True)

        with open("data/livres.txt", "w", encoding="utf-8") as f:
            for l in self.Livres:
                line = f"{l.ISBN};{l.titre};{l.auteur};{l.annee};{l.genre};{l.status}\n"
                f.write(line)

        with open("data/membres.txt", "w", encoding="utf-8") as f:
            for m in self.Membres:
                livres_ids = ",".join([livre.ISBN for livre in m.livres_empruntes])
                line = f"{m.ID};{m.nom};{livres_ids}\n"
                f.write(line)

        return "Données sauvegardées dans fichiers texte"

    def Charger(self):
        try:
            with open("data/livres.txt", "r", encoding="utf-8") as f:
                for line in f:
                    isbn, titre, auteur, annee, genre, status = line.strip().split(";")
                    livre = Livre(isbn, titre, auteur, annee, genre)
                    livre.status = status == 'True'
                    self.Livres.append(livre)
        except FileNotFoundError:
            pass

        try:
            with open("data/membres.txt", "r", encoding="utf-8") as f:
                for line in f:
                    id, nom, livres_str = line.strip().split(";")
                    membre = Membre(id, nom)
                    if livres_str:
                        livres_ids = livres_str.split(",")
                        for isbn in livres_ids:
                            livre = next((l for l in self.Livres if l.ISBN == isbn), None)
                            if livre:
                                membre.livres_empruntes.append(livre)
                    self.Membres.append(membre)
        except FileNotFoundError:
            pass

    def Enregistrer_Historique(self, id_membre, isbn, action):
        #os.makedirs("data", exist_ok=True)
        with open("data/historique.csv", "a", newline='', encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([
                datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                isbn,
                id_membre,
                action
            ])
