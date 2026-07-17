"""Nettoyage des comptes de test, service de la plateforme simule."""

from urllib.parse import parse_qs, urlparse

import pytest
import requests
import responses

from app.inscription import supprimer_compte

BASE_URL_DE_TEST = "http://plateforme.test"
URL_API_USERS = f"{BASE_URL_DE_TEST}/api/users"


@pytest.fixture
def base_url_fixe(monkeypatch):
    """Fige BASE_URL pour que le test ne dependent pas du .env de la machine."""
    monkeypatch.setenv("BASE_URL", BASE_URL_DE_TEST)


@pytest.mark.unit
@responses.activate
def test_la_suppression_appelle_l_api_avec_l_email(base_url_fixe, donnees_apprenant):
    # Arrange
    responses.add(responses.DELETE, URL_API_USERS, status=204)

    # Act
    supprimer_compte(donnees_apprenant["email"])

    # Assert
    assert len(responses.calls) == 1, "L'API de suppression doit etre appelee une fois"
    # L'email est encode dans l'URL (@ -> %40) : on compare le parametre decode.
    parametres = parse_qs(urlparse(responses.calls[0].request.url).query)
    assert parametres["email"] == [donnees_apprenant["email"]], (
        f"L'API doit recevoir l'email du compte a supprimer, recu : {parametres}"
    )


@pytest.mark.unit
@responses.activate
def test_une_panne_du_service_n_interrompt_pas_le_teardown(base_url_fixe, donnees_apprenant):
    # Arrange
    # Le nettoyage tourne apres le test : s'il levait, il transformerait un test
    # vert en erreur. Il doit donc absorber une panne reseau.
    responses.add(
        responses.DELETE,
        URL_API_USERS,
        body=requests.ConnectionError("service injoignable"),
    )

    # Act / Assert : aucune exception ne doit remonter.
    supprimer_compte(donnees_apprenant["email"])
