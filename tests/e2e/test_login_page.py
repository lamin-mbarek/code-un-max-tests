"""TEST-3 : premier test E2E : la plateforme repond et sert bien la page de login."""

import pytest
from selenium.webdriver.common.by import By


@pytest.mark.e2e
def test_la_page_de_login_affiche_le_formulaire_de_connexion(driver, base_url):
    # Arrange / Act
    driver.get(f"{base_url}/login")

    # Assert
    assert "Connexion" in driver.title, f"Titre inattendu : {driver.title!r}"
    assert driver.find_element(By.ID, "email").is_displayed(), "Le champ email doit etre visible"
    assert driver.find_element(By.ID, "submit").is_displayed(), "Le bouton de connexion doit etre visible"
