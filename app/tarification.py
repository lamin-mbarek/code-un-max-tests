"""Calcul du prix d'inscription a un ou plusieurs cours."""

# 40 EUR le cours : cohérent avec les 4000 centimes envoyes a l'API de paiement
# dans app/inscription.py.
PRIX_UNITAIRE = 40.0

# La remise de fidelite s'applique des que l'inscription porte sur 3 cours.
SEUIL_REMISE_FIDELITE = 3
TAUX_REMISE_FIDELITE = 0.15


def prix_inscription(nb_cours: int) -> float:
    """Renvoie le prix total d'une inscription a nb_cours cours.

    Une remise de fidelite de 15 % porte sur le total des que l'apprenant
    s'inscrit a un 3e cours.
    """
    if nb_cours < 0:
        raise ValueError(f"Le nombre de cours ne peut pas etre negatif : {nb_cours}")

    total = nb_cours * PRIX_UNITAIRE
    if nb_cours >= SEUIL_REMISE_FIDELITE:
        total *= 1 - TAUX_REMISE_FIDELITE

    return round(total, 2)
