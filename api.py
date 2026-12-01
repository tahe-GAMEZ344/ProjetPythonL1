"""api.py - Module qui parle à l'API Frankfurter (taux de change, sans clé).

Rôle : récupérer le taux entre deux monnaies et convertir un montant.
Ce module ne sauvegarde rien : il renvoie un résultat, ou None en cas d'erreur.
"""

import requests

URL = "https://api.frankfurter.dev/v2/rate"
TIMEOUT = 10  # secondes


def get_taux(base, cible):
    """Renvoie le taux de change base -> cible (ex: 'EUR', 'USD'), ou None si erreur."""
    base = base.strip().upper()
    cible = cible.strip().upper()
    url = f"{URL}/{base}/{cible}"

    try:
        reponse = requests.get(url, timeout=TIMEOUT)
    except requests.exceptions.RequestException as e:
        print(f"Erreur réseau : {e}")
        return None

    if reponse.status_code != 200:
        print(f"Erreur API : statut {reponse.status_code} (monnaie inconnue ?)")
        return None

    try:
        data = reponse.json()
    except ValueError:
        print("Erreur : la réponse n'est pas du JSON valide.")
        return None

    # Format attendu : {"date": "...", "base": "EUR", "quote": "USD", "rate": 1.17}
    if "rate" in data:
        return data["rate"]

    # Au cas où l'API renverrait l'ancien format : {"rates": {"USD": 1.17}}
    if "rates" in data and cible in data["rates"]:
        return data["rates"][cible]

    print("Erreur : taux introuvable dans la réponse. Voici le JSON reçu :")
    print(data)
    return None


def convertir(montant, base, cible):
    """Convertit un montant. Renvoie un dict {montant, base, cible, taux, resultat} ou None."""
    taux = get_taux(base, cible)
    if taux is None:
        return None

    return {
        "montant": montant,
        "base": base.strip().upper(),
        "cible": cible.strip().upper(),
        "taux": taux,
        "resultat": round(montant * taux, 2),
    }


# Petit test : python api.py
if __name__ == "__main__":
    print(convertir(100, "EUR", "USD"))
