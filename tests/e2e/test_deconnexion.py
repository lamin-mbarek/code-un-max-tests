"""Parcours de deconnexion."""

import pytest

from pages import LoginPage


@pytest.mark.e2e
def test_la_deconnexion_ramene_a_l_ecran_de_login(session_connectee):
    # Arrange
    tableau_de_bord = session_connectee

    # Act
    page = tableau_de_bord.se_deconnecter()

    # Assert
    assert isinstance(page, LoginPage), "La deconnexion doit ramener a la page de login"
    assert page.formulaire_est_affiche(), (
        "Le formulaire de connexion doit etre visible apres deconnexion"
    )
