"""TEST-1 : premier test unitaire sur une fonction pure de la plateforme.

email_valide() ne touche ni le reseau ni la base : c'est ce qui en fait
une cible legitime pour un test unitaire (rapide et stable).
"""

import pytest

from app.validation import email_valide


@pytest.mark.unit
@pytest.mark.parametrize(
    "adresse",
    [
        "eleve@codeunmax.fr",
        "prenom.nom@codeunmax.fr",
        "apprenant+cours@sous.domaine.fr",
    ],
)
def test_email_bien_forme_est_accepte(adresse):
    assert email_valide(adresse) is True, f"{adresse!r} est une adresse valide"


@pytest.mark.unit
@pytest.mark.parametrize(
    ("adresse", "raison"),
    [
        ("eleve.codeunmax.fr", "il manque l'arobase"),
        ("eleve@codeunmax", "le domaine n'a pas d'extension"),
        ("eleve@1@codeunmax.fr", "il y a deux arobases"),
        ("@codeunmax.fr", "la partie locale est vide"),
        ("eleve@", "le domaine est vide"),
        ("", "l'adresse est vide"),
        (".eleve@codeunmax.fr", "la partie locale commence par un point"),
        ("eleve.@codeunmax.fr", "la partie locale finit par un point"),
        ("eleve@.codeunmax.fr", "le domaine commence par un point"),
        ("eleve@codeunmax.fr.", "le domaine finit par un point"),
        ("eleve..nom@codeunmax.fr", "la partie locale a deux points consecutifs"),
        ("eleve@codeunmax..fr", "le domaine a deux points consecutifs"),
    ],
)
def test_email_mal_forme_est_refuse(adresse, raison):
    assert email_valide(adresse) is False, f"{adresse!r} doit etre refusee : {raison}"
