import tkinter as tk
from tkinter import messagebox, simpledialog, ttk
from bibliotheque import Bibliotheque, Livre, Membre
from visualisation import diagramme_circulaire_genres, histogramme_auteurs, courbe_activite_emprunts

# Initialiser la bibliothèque
data = Bibliotheque()
data.Charger()

# -----------------------------
# Fonctions de gestion
# -----------------------------
def ajouter_livre():
    fenetre = tk.Toplevel(root)
    fenetre.title("Ajouter un livre")

    champs = ["ISBN", "Titre", "Auteur", "Année", "Genre"]
    entrees = {}

    for i, champ in enumerate(champs):
        tk.Label(fenetre, text=champ).grid(row=i, column=0)
        entrees[champ] = tk.Entry(fenetre)
        entrees[champ].grid(row=i, column=1)

    def valider():
        valeurs = [entrees[c].get() for c in champs]
        if all(valeurs):
            livre = Livre(*valeurs)
            msg = data.Ajouter_Livre(livre)
            messagebox.showinfo("Info", msg)
            fenetre.destroy()
        else:
            messagebox.showwarning("Champ manquant", "Tous les champs sont obligatoires.")

    tk.Button(fenetre, text="Ajouter", command=valider).grid(row=len(champs), column=0, columnspan=2)

def supprimer_livre():
    isbn = simpledialog.askstring("Supprimer un livre", "Entrez l'ISBN du livre :")
    if isbn:
        msg = data.Supprimer_Livre(isbn)
        messagebox.showinfo("Résultat", msg)

def ajouter_membre():
    fenetre = tk.Toplevel(root)
    fenetre.title("Ajouter un membre")

    tk.Label(fenetre, text="ID").grid(row=0, column=0)
    id_entry = tk.Entry(fenetre)
    id_entry.grid(row=0, column=1)

    tk.Label(fenetre, text="Nom").grid(row=1, column=0)
    nom_entry = tk.Entry(fenetre)
    nom_entry.grid(row=1, column=1)

    def valider():
        id = id_entry.get()
        nom = nom_entry.get()
        if id and nom:
            membre = Membre(id, nom)
            msg = data.Ajouter_Membre(membre)
            messagebox.showinfo("Info", msg)
            fenetre.destroy()
        else:
            messagebox.showwarning("Champ manquant", "Tous les champs sont obligatoires.")

    tk.Button(fenetre, text="Ajouter", command=valider).grid(row=2, column=0, columnspan=2)

def supprimer_membre():
    id = simpledialog.askstring("Supprimer un membre", "Entrez l'ID du membre :")
    if id:
        msg = data.Supprimer_Membre(id)
        messagebox.showinfo("Résultat", msg)

def emprunter_livre():
    id = simpledialog.askstring("Emprunter", "ID membre :")
    isbn = simpledialog.askstring("Emprunter", "ISBN livre :")
    try:
        msg = data.Emprunter_Livre(id, isbn)
        messagebox.showinfo("Info", msg)
    except Exception as e:
        messagebox.showerror("Erreur", str(e))

def rendre_livre():
    id = simpledialog.askstring("Retour", "ID membre :")
    isbn = simpledialog.askstring("Retour", "ISBN livre :")
    try:
        msg = data.Rendre_Livre(isbn, id)
        messagebox.showinfo("Info", msg)
    except Exception as e:
        messagebox.showerror("Erreur", str(e))

def afficher_livres():
    fenetre = tk.Toplevel(root)
    fenetre.title("Liste des Livres")
    tree = ttk.Treeview(fenetre, columns=("ISBN", "Titre", "Statut"), show='headings')
    tree.heading("ISBN", text="ISBN")
    tree.heading("Titre", text="Titre")
    tree.heading("Statut", text="Statut")
    for l in data.Livres:
        statut = "Disponible" if l.status else "Emprunté"
        tree.insert("", tk.END, values=(l.ISBN, l.titre, statut))
    tree.pack(fill=tk.BOTH, expand=True)

def afficher_membres():
    fenetre = tk.Toplevel(root)
    fenetre.title("Liste des Membres")
    tree = ttk.Treeview(fenetre, columns=("ID", "Nom"), show='headings')
    tree.heading("ID", text="ID")
    tree.heading("Nom", text="Nom")
    for m in data.Membres:
        tree.insert("", tk.END, values=(m.ID, m.nom))
    tree.pack(fill=tk.BOTH, expand=True)

def afficher_statistiques():
    def choisir():
        choix = combo.get()
        if choix == "Diagramme circulaire (Genres)":
            diagramme_circulaire_genres(data)
        elif choix == "Histogramme (Auteurs)":
            histogramme_auteurs(data)
        elif choix == "Courbe d'activité (30 derniers jours)":
            courbe_activite_emprunts()
        messagebox.showinfo("Info", "Graphique enregistré dans le dossier 'assets'.")
        fenetre.destroy()

    fenetre = tk.Toplevel(root)
    fenetre.title("Statistiques")
    tk.Label(fenetre, text="Choisissez un graphique :").pack(pady=10)

    combo = ttk.Combobox(fenetre, values=[
        "Diagramme circulaire (Genres)",
        "Histogramme (Auteurs)",
        "Courbe d'activité (30 derniers jours)"
    ])
    combo.pack(pady=5)
    combo.current(0)

    tk.Button(fenetre, text="Générer", command=choisir).pack(pady=10)

def sauvegarder_et_quitter():
    messagebox.showinfo("Info", data.Sauvegarder())
    root.destroy()

# -----------------------------
# Interface graphique
# -----------------------------
root = tk.Tk()
root.title("Gestion de Bibliothèque")
root.geometry("600x400")

frame = tk.Frame(root)
frame.pack(pady=20)

# LIVRES
tk.Label(frame, text="Livres", font=("Arial", 12, "bold")).grid(row=0, column=0, pady=5)
tk.Button(frame, text="Ajouter", width=20, command=ajouter_livre).grid(row=1, column=0, padx=5, pady=2)
tk.Button(frame, text="Supprimer", width=20, command=supprimer_livre).grid(row=2, column=0, padx=5, pady=2)
tk.Button(frame, text="Afficher", width=20, command=afficher_livres).grid(row=3, column=0, padx=5, pady=2)

# MEMBRES
tk.Label(frame, text="Membres", font=("Arial", 12, "bold")).grid(row=0, column=1, pady=5)
tk.Button(frame, text="Inscrire", width=20, command=ajouter_membre).grid(row=1, column=1, padx=5, pady=2)
tk.Button(frame, text="Supprimer", width=20, command=supprimer_membre).grid(row=2, column=1, padx=5, pady=2)
tk.Button(frame, text="Afficher", width=20, command=afficher_membres).grid(row=3, column=1, padx=5, pady=2)

# EMPRUNTS
tk.Label(frame, text="Emprunts", font=("Arial", 12, "bold")).grid(row=0, column=2, pady=5)
tk.Button(frame, text="Emprunter", width=20, command=emprunter_livre).grid(row=1, column=2, padx=5, pady=2)
tk.Button(frame, text="Rendre", width=20, command=rendre_livre).grid(row=2, column=2, padx=5, pady=2)

# STATS & SAUVEGARDE
tk.Button(root, text="Statistiques", width=25, command=afficher_statistiques).pack(pady=10)
tk.Button(root, text="Sauvegarder et quitter", width=25, command=sauvegarder_et_quitter).pack(pady=10)

root.mainloop()
