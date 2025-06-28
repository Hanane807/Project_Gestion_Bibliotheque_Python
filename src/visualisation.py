import matplotlib.pyplot as plt
from collections import Counter
from datetime import datetime, timedelta
import csv
import os
import bibliotheque
import os

def diagramme_circulaire_genres(bibliotheque):
    genres = [livre.genre for livre in bibliotheque.Livres]
    compte = Counter(genres)
    labels = compte.keys()
    sizes = compte.values()

    plt.figure(figsize=(8,6))
    plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=140)
    plt.title("Répartition des livres par genre")
    #os.makedirs("assets", exist_ok=True)  # ← assure que le dossier existe
    plt.savefig("assets/stats_genres.png")
    plt.close()

def histogramme_auteurs(bibliotheque):
    auteurs = [livre.auteur for livre in bibliotheque.Livres]
    compte = Counter(auteurs).most_common(10)
    labels, counts = zip(*compte) if compte else ([], [])

    plt.figure(figsize=(10,6))
    plt.bar(labels, counts, color='skyblue')
    plt.xticks(rotation=45, ha='right')
    plt.title("Top 10 des auteurs les plus populaires")
    plt.savefig("assets/stats_auteurs.png")
    plt.show()


def courbe_activite_emprunts():
    chemin = "data/historique.csv"
    if not os.path.exists(chemin):
        print("Aucun historique trouvé. Veuillez emprunter au moins un livre pour générer des statistiques.")
        return

    dates = []

    with open(chemin, newline='', encoding='utf-8') as f:
        reader = csv.reader(f)
        for row in reader:
            if not row or row[0].startswith("Date"):  # ignorer l'en-tête
                continue
            if len(row) < 4:
                continue
            date_str, isbn, id_membre, action = row
            if action.strip().lower() == "emprunt":
                dates.append(date_str.split(" ")[0])  # ne prendre que la date sans l’heure

    if not dates:
        print("Aucune activité d’emprunt enregistrée.")
        return

    from collections import Counter
    date_counts = Counter(dates)
    sorted_dates = sorted(date_counts.items())

    x = [d for d, _ in sorted_dates]
    y = [c for _, c in sorted_dates]

    plt.figure(figsize=(10, 5))
    plt.plot(x, y, marker='o')
    plt.title("Activité d'emprunts - 30 derniers jours")
    plt.xlabel("Date")
    plt.ylabel("Nombre d'emprunts")
    plt.xticks(rotation=45)
    plt.tight_layout()
    #os.makedirs("assets", exist_ok=True)
    plt.savefig("assets/stats_emprunts.png")
    plt.close()
    print("Courbe enregistrée dans assets/stats_emprunts.png")
