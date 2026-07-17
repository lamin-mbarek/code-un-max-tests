"""Parcours d'inscription a un cours via le formulaire.

Utilise la fixture apprenant : plus aucun nom ni email ecrit en dur, et le
compte cree est supprime apres le test.
"""

import pytest

from pages import InscriptionPage


@pytest.mark.e2e
def test_l_inscription_a_un_cours_affiche_une_confirmation(session_connectee, apprenant):
    # Arrange
    catalogue = session_connectee.ouvrir_catalogue()
    motivation = f"Je suis {apprenant['nom']} et je souhaite approfondir Python."

    # Act
    inscription = catalogue.s_inscrire_au_cours("Python avance")
    inscription.remplir_et_valider(apprenant["nom"], motivation)

    # Assert
    assert isinstance(inscription, InscriptionPage), "Le clic doit mener au formulaire d'inscription"
    assert inscription.confirmation_est_affichee(), (
        "Un message de confirmation doit s'afficher apres soumission du formulaire"
    )
