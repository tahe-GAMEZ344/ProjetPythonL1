"""donnees.py - Module qui lit et enregistre les conversions dans un fichier JSON.

Rôle : garder l'historique. Ce module ne parle pas à Internet.
"""

import json
from datetime import datetime

FICHIER = "conversions.json"



def charger():
    """Lit le fichier et renvoie la liste des conversions (liste vide si rien)."""
    try:
        with open(FICHIER, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []  # Normal au 1er lancement
    except json.JSONDecodeError:
        print("Fichier abîmé : on repart avec un historique vide.")
        return []


def sauvegarder(liste):
    """Écrit toute la liste dans le fichier."""
    with open(FICHIER, "w", encoding="utf-8") as f:
        json.dump(liste, f, indent=2, ensure_ascii=False)


def ajouter(conversion):
    """Ajoute une conversion (dict venant de api.convertir) avec la date, puis sauvegarde."""
    liste = charger()
    conversion["date"] = datetime.now().strftime("%Y-%m-%d %H:%M")
    liste.append(conversion)
    sauvegarder(liste)
