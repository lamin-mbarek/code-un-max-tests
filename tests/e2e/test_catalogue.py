"""Parcours catalogue (TEST-4 refactore en Page Object Model).

Part du tableau de bord grace a session_connectee : le code de login n'apparait
plus dans le test.
"""

import pytest

from pages import CataloguePage


@pytest.mark.e2e
def test_le_catalogue_affiche_des_cours_au_titre_non_vide(session_connectee):
    # Arrange / Act
    catalogue = session_connectee.ouvrir_catalogue()

    # Assert
    assert isinstance(catalogue, CataloguePage), "Le lien Catalogue doit mener au catalogue"
    assert catalogue.nombre_de_cours() > 0, "Le catalogue doit proposer au moins un cours"
    titres = catalogue.titres_des_cours()
    assert all(titres), f"Tous les cours doivent avoir un titre non vide, obtenu : {titres}"


@pytest.mark.e2e
def test_le_catalogue_propose_le_cours_attendu(session_connectee):
    # Arrange
    catalogue = session_connectee.ouvrir_catalogue()

    # Act
    titres = catalogue.titres_des_cours()

    # Assert
    assert "Python avance" in titres, (
        f"Le cours 'Python avance' devrait etre au catalogue, cours trouves : {titres}"
    )
