"""Parcours de connexion (TEST-3 refactore en Page Object Model).

Ces deux tests n'utilisent volontairement PAS la fixture session_connectee :
si le login casse, on veut le voir ici et pas sous la forme de dix tests rouges
dont on ne saurait pas dire s'ils accusent le login ou leur propre parcours.
"""

import pytest

from pages import DashboardPage, LoginPage


@pytest.mark.e2e
def test_la_page_de_login_affiche_le_formulaire_de_connexion(driver, base_url):
    # Arrange / Act
    page_login = LoginPage(driver, base_url).ouvrir()

    # Assert
    assert "Connexion" in driver.title, f"Titre de l'onglet inattendu : {driver.title!r}"
    assert page_login.formulaire_est_affiche(), "Le champ email et le bouton doivent etre visibles"


@pytest.mark.e2e
def test_un_login_valide_conduit_au_tableau_de_bord(driver, base_url, compte_de_test):
    # Arrange
    email, mot_de_passe = compte_de_test
    page_login = LoginPage(driver, base_url).ouvrir()

    # Act
    page = page_login.login(email, mot_de_passe)

    # Assert
    assert isinstance(page, DashboardPage), (
        f"Un login valide doit mener au tableau de bord, obtenu : {type(page).__name__}"
    )
    assert page.est_affiche(), "Le tableau de bord doit etre affiche apres connexion"
