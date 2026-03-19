import json
import os

FILENAME = "depenses.json"

def charger_depenses():
    if os.path.exists(FILENAME):
        with open(FILENAME, "r") as f:
            return json.load(f)
    return []

def sauvegarder_depenses(depenses):
    with open(FILENAME, "w") as f:
        json.dump(depenses, f, indent=4)

def ajouter_depense(depenses):
    nom = input("Nom : ")
    montant = float(input("Montant : "))
    categorie = input("Catégorie : ")

    depenses.append({
        "nom": nom,
        "montant": montant,
        "categorie": categorie
    })

    sauvegarder_depenses(depenses)
    print("✅ Ajoutée !")

def afficher_depenses(depenses):
    if not depenses:
        print("Aucune dépense.")
        return

    for i, d in enumerate(depenses, 1):
        print(f"{i}. {d['nom']} - {d['montant']}€ ({d['categorie']})")

def total_depenses(depenses):
    total = sum(d["montant"] for d in depenses)
    print(f"💰 Total : {total}€")

def stats_par_categorie(depenses):
    stats = {}

    for d in depenses:
        cat = d["categorie"]
        stats[cat] = stats.get(cat, 0) + d["montant"]

    print("\n📊 Dépenses par catégorie :")
    for cat, montant in stats.items():
        print(f"{cat} : {montant}€")

def supprimer_depense(depenses):
    afficher_depenses(depenses)
    try:
        choix = int(input("Numéro à supprimer : ")) - 1
        if 0 <= choix < len(depenses):
            supprimee = depenses.pop(choix)
            sauvegarder_depenses(depenses)
            print(f"🗑️ Supprimé : {supprimee['nom']}")
        else:
            print("Numéro invalide")
    except:
        print("Erreur")

def menu():
    depenses = charger_depenses()

    while True:
        print("\n=== GESTIONNAIRE DE DEPENSES ===")
        print("1. Ajouter")
        print("2. Voir")
        print("3. Total")
        print("4. Stats par catégorie")
        print("5. Supprimer")
        print("6. Quitter")

        choix = input("Choix : ")

        if choix == "1":
            ajouter_depense(depenses)
        elif choix == "2":
            afficher_depenses(depenses)
        elif choix == "3":
            total_depenses(depenses)
        elif choix == "4":
            stats_par_categorie(depenses)
        elif choix == "5":
            supprimer_depense(depenses)
        elif choix == "6":
            print("Bye 👋")
            break
        else:
            print("Choix invalide")

menu()
