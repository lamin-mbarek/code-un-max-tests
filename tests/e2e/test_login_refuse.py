"""Parcours de connexion refusee, parametre sur plusieurs jeux invalides."""

import pytest

from pages import LoginPage


@pytest.mark.e2e
@pytest.mark.parametrize(
    ("email", "mot_de_passe", "message_attendu"),
    [
        pytest.param(
            "eleve.test@codeunmax.fr", "MauvaisMotDePasse", "Identifiants invalides",
            id="mot_de_passe_incorrect",
        ),
        pytest.param(
            "inconnu@codeunmax.fr", "Test1234!", "Identifiants invalides",
            id="utilisateur_inconnu",
        ),
        pytest.param(
            "", "Test1234!", "Les champs obligatoires",
            id="email_vide",
        ),
        pytest.param(
            "eleve.test@codeunmax.fr", "", "Les champs obligatoires",
            id="mot_de_passe_vide",
        ),
    ],
)
def test_un_login_refuse_reste_sur_la_page_et_explique_pourquoi(
    driver, base_url, email, mot_de_passe, message_attendu
):
    # Arrange
    page_login = LoginPage(driver, base_url).ouvrir()

    # Act
    page = page_login.login(email, mot_de_passe)

    # Assert
    assert isinstance(page, LoginPage), "Un login refuse doit laisser sur la page de connexion"
    message = page.message_erreur()
    assert message_attendu in message, (
        f"Message d'erreur attendu contenant {message_attendu!r}, obtenu : {message!r}"
    )
