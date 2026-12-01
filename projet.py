"""produit.py - Le menu du produit : « Envoyer de l'argent à ma famille ».

Lancer avec : python produit.py
Il utilise api.py (taux de change) et donnees.py (historique).
"""

import api
import donees

def demander_montant():
    """Demande un montant positif. Renvoie un float, ou None si la saisie est invalide."""
    saisie = input("Montant à envoyer : ").strip().replace(",", ".")
    try:
        montant = float(saisie)
    except ValueError:
        print("Saisie invalide : entrez un nombre (ex: 50 ou 12.5).")
        return None

    if montant <= 0:
        print("Le montant doit être supérieur à 0.")
        return None
    return montant

def faire_conversion():
    montant = demander_montant()
    if montant is None:
        return

    base = input("Votre monnaie (ex: TND,EUR,...) [EUR] : ").strip().upper() or "EUR"
    cible = input("Monnaie du pays de destination (ex: USD, MAD, XOF) : ").strip().upper()
    if not cible:
        print("Vous devez entrer une monnaie.")
        return None

    resultat = api.convertir(montant, base, cible)
    if resultat is None:
        print("La conversion a échoué. Rien n'a été enregistré.")
        return None

    print(f"\n{resultat['montant']} {resultat['base']} = "
          f"{resultat['resultat']} {resultat['cible']} (taux : {resultat['taux']})")
    donees.ajouter(resultat)
    print("Conversion enregistrée.")

def afficher_historique():
    liste = donees.charger()
    if not liste:
        print("Aucune conversion enregistrée pour l'instant.")
        return None

    print(f"\n--- Historique ({len(liste)} conversion(s)) ---")
    for c in liste:
        print(f"{c['date']} | {c['montant']} {c['base']} -> "
              f"{c['resultat']} {c['cible']} (taux {c['taux']})")


def main():
    while True:
        print("\n=== Envoyer de l'argent à ma famille ===")
        print("1. Faire une conversion")
        print("2. Voir l'historique")
        print("3. Quitter")
        choix = input("Votre choix : ").strip()

        if choix == "1":
            faire_conversion()
        elif choix == "2":
            afficher_historique()
        elif choix == "3":
            print("Au revoir !")
            break
        else:
            print("Choix invalide : tapez 1, 2 ou 3.")


if __name__ == "__main__":
    main()
