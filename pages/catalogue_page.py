"""Page Object du catalogue de cours."""

from __future__ import annotations

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CataloguePage(BasePage):
    URL_RELATIVE = "/catalogue"

    CARTES_COURS = (By.CSS_SELECTOR, ".cours-card")
    TITRES_COURS = (By.CSS_SELECTOR, ".cours-titre")

    def nombre_de_cours(self) -> int:
        return len(self.driver.find_elements(*self.CARTES_COURS))

    def titres_des_cours(self) -> list[str]:
        return [titre.strip() for titre in self.textes_de(self.TITRES_COURS)]

    def _lien_inscription_du_cours(self, nom: str):
        """Construit le locator du lien 'S inscrire' de la carte portant ce titre."""
        return (
            By.XPATH,
            f"//div[contains(@class, 'cours-card')]"
            f"[.//*[contains(@class, 'cours-titre') and normalize-space()='{nom}']]//a",
        )

    def s_inscrire_au_cours(self, nom: str):
        self.cliquer(self._lien_inscription_du_cours(nom))

        from pages.inscription_page import InscriptionPage

        return InscriptionPage(self.driver, self.base_url)
