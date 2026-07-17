"""Socle commun a tous les Page Objects.

BasePage regroupe la mecanique Selenium bas niveau. Elle ne connait aucun
locator : ils lui sont toujours passes en parametre sous forme de tuple
(By.X, "valeur"). C'est ce qui permet de changer un selecteur dans une seule
page sans toucher a cette classe ni aux tests.
"""

from __future__ import annotations

import os
from urllib.parse import urljoin

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

Locator = tuple[str, str]

# Une seule strategie d'attente pour toute la suite : des attentes explicites
# de 10 s. Pas de time.sleep, dont les temporisations s'additionnent.
DELAI_ATTENTE = 10


class BasePage:
    URL_RELATIVE: str = ""

    def __init__(self, driver: WebDriver, base_url: str | None = None):
        self.driver = driver
        self.base_url = base_url or os.getenv("BASE_URL", "http://localhost:8000")
        self.attente = WebDriverWait(driver, DELAI_ATTENTE)

    def ouvrir(self) -> BasePage:
        """Ouvre l'URL de la page et renvoie le Page Object pour chainer les appels."""
        self.driver.get(urljoin(self.base_url.rstrip("/") + "/", self.URL_RELATIVE.lstrip("/")))
        return self

    def saisir(self, locator: Locator, texte: str) -> BasePage:
        champ = self.attente.until(EC.visibility_of_element_located(locator))
        champ.clear()
        champ.send_keys(texte)
        return self

    def cliquer(self, locator: Locator) -> BasePage:
        self.attente.until(EC.element_to_be_clickable(locator)).click()
        return self

    def texte_de(self, locator: Locator) -> str:
        return self.attente.until(EC.visibility_of_element_located(locator)).text

    def textes_de(self, locator: Locator) -> list[str]:
        """Renvoie le texte de tous les elements correspondants (liste vide si aucun)."""
        return [element.text for element in self.driver.find_elements(*locator)]

    def est_present(self, locator: Locator) -> bool:
        """Renvoie un booleen plutot que de lever TimeoutException.

        Un test qui verifie une absence obtient ainsi un assert lisible au lieu
        d'une erreur Selenium.
        """
        try:
            self.attente.until(EC.visibility_of_element_located(locator))
        except TimeoutException:
            return False
        return True
