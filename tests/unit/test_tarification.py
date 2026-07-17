"""TEST-9 : regle de tarification, developpee en TDD (Red -> Green -> Refactor).

Regle metier : la plateforme applique une remise de fidelite de 15 % sur
l'inscription a un 3e cours d'un meme apprenant.

Hypothese retenue, car l'enonce enumere les paliers "1 cours, 2 cours, 3 cours
et plus" : la remise porte sur le total de l'inscription des que celle-ci
comporte 3 cours ou plus. Le prix unitaire d'un cours est de 40 EUR, cohérent
avec le montant de 4000 centimes envoye a l'API de paiement dans
app/inscription.py.
"""

import pytest

from app.tarification import prix_inscription


@pytest.mark.unit
@pytest.mark.parametrize(
    ("nb_cours", "prix_attendu"),
    [
        pytest.param(0, 0.0, id="aucun_cours"),
        pytest.param(1, 40.0, id="1_cours_plein_tarif"),
        pytest.param(2, 80.0, id="2_cours_plein_tarif"),
        pytest.param(3, 102.0, id="3_cours_remise_15_pourcent"),
        pytest.param(4, 136.0, id="4_cours_remise_15_pourcent"),
        pytest.param(5, 170.0, id="5_cours_remise_15_pourcent"),
    ],
)
def test_prix_inscription_applique_la_remise_a_partir_du_troisieme_cours(nb_cours, prix_attendu):
    assert prix_inscription(nb_cours) == prix_attendu, (
        f"{nb_cours} cours devrait couter {prix_attendu} EUR"
    )


@pytest.mark.unit
def test_la_remise_ne_s_applique_pas_avant_le_troisieme_cours():
    # Le 2e cours est encore au plein tarif : c'est le passage au 3e qui declenche
    # la remise. On verifie le palier plutot qu'une valeur isolee.
    assert prix_inscription(2) == 2 * 40.0, "Deux cours doivent rester au plein tarif"
    assert prix_inscription(3) < 3 * 40.0, "Trois cours doivent beneficier de la remise"


@pytest.mark.unit
def test_la_remise_vaut_exactement_15_pourcent():
    plein_tarif = 3 * 40.0
    assert prix_inscription(3) == pytest.approx(plein_tarif * 0.85), (
        "La remise fidelite doit etre de 15 % du total"
    )


@pytest.mark.unit
def test_un_nombre_de_cours_negatif_est_refuse():
    with pytest.raises(ValueError):
        prix_inscription(-1)
