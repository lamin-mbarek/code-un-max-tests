"""TEST-4 : deuxieme test E2E, sur un parcours different : le catalogue de cours."""

import pytest
from selenium.webdriver.common.by import By


@pytest.mark.e2e
def test_le_catalogue_affiche_au_moins_un_cours_titre(driver, base_url):
    # Arrange / Act
    driver.get(f"{base_url}/catalogue")
    cartes = driver.find_elements(By.CSS_SELECTOR, ".cours-card")

    # Assert
    # find_elements renvoie une liste : on verifie sa longueur avant d'indexer.
    assert len(cartes) > 0, "Le catalogue doit proposer au moins un cours"
    for carte in cartes:
        titre = carte.find_element(By.CSS_SELECTOR, ".cours-titre").text
        assert titre.strip() != "", "Chaque cours du catalogue doit avoir un titre non vide"
