"""Inscription a un cours payant, avec le service de paiement externe simule.

L'API de paiement de la plateforme est un service tiers : on la mocke pour ne
dependre ni du fournisseur ni du reseau. Ces tests sont marques 'unit' car ils
sont rapides et hermetiques : ils tournent dans le job CI des tests unitaires.
"""

import pytest
import responses

from app.inscription import inscrire_cours_payant

API_PAIEMENT = "https://paiement.codeunmax.fr/api/charge"
BASE_URL = "http://localhost:8000"


@pytest.mark.unit
@responses.activate
def test_un_paiement_accepte_confirme_l_inscription(donnees_apprenant):
    # Arrange
    responses.add(responses.POST, API_PAIEMENT, json={"status": "accepted"}, status=200)

    # Act
    resultat = inscrire_cours_payant(
        base_url=BASE_URL,
        payment_api=API_PAIEMENT,
        apprenant=donnees_apprenant,
        cours_id="python-avance",
    )

    # Assert
    assert resultat["ok"] is True, f"Un paiement accepte doit confirmer l'inscription : {resultat}"
    assert resultat["message"] == "Inscription confirmee"
    # Prouve qu'aucun appel n'est parti sur le vrai service.
    assert len(responses.calls) == 1, "L'API de paiement doit avoir ete appelee exactement une fois"


@pytest.mark.unit
@responses.activate
def test_un_paiement_refuse_bloque_l_inscription_et_explique_pourquoi(donnees_apprenant):
    # Arrange
    # 402 Payment Required : le cas d'echec est le plus revelateur, c'est lui
    # qui prouve que la plateforme gere proprement un refus.
    responses.add(responses.POST, API_PAIEMENT, json={"status": "refused"}, status=402)

    # Act
    resultat = inscrire_cours_payant(
        base_url=BASE_URL,
        payment_api=API_PAIEMENT,
        apprenant=donnees_apprenant,
        cours_id="python-avance",
    )

    # Assert
    assert resultat["ok"] is False, f"Un paiement refuse ne doit pas inscrire l'apprenant : {resultat}"
    assert "Paiement refuse" in resultat["message"], (
        f"Le message doit expliquer le refus, obtenu : {resultat['message']!r}"
    )


@pytest.mark.unit
@responses.activate
def test_une_panne_du_service_de_paiement_remonte_une_erreur(donnees_apprenant):
    # Arrange
    responses.add(responses.POST, API_PAIEMENT, json={"error": "boom"}, status=500)

    # Act / Assert
    # raise_for_status doit laisser remonter l'erreur : on ne veut pas qu'une
    # panne du fournisseur passe pour une inscription reussie.
    with pytest.raises(Exception):
        inscrire_cours_payant(
            base_url=BASE_URL,
            payment_api=API_PAIEMENT,
            apprenant=donnees_apprenant,
            cours_id="python-avance",
        )
