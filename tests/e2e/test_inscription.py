"""Parcours d'inscription a un cours via le formulaire."""

import pytest

from pages import InscriptionPage


@pytest.mark.e2e
def test_l_inscription_a_un_cours_affiche_une_confirmation(session_connectee):
    # Arrange
    catalogue = session_connectee.ouvrir_catalogue()

    # Act
    inscription = catalogue.s_inscrire_au_cours("Python avance")
    inscription.remplir_et_valider("Lamin Mbarek", "Je souhaite approfondir Python.")

    # Assert
    assert isinstance(inscription, InscriptionPage), "Le clic doit mener au formulaire d'inscription"
    assert inscription.confirmation_est_affichee(), (
        "Un message de confirmation doit s'afficher apres soumission du formulaire"
    )
