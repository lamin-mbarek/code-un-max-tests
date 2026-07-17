"""Page Object du tableau de bord de l'apprenant."""

from __future__ import annotations

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class DashboardPage(BasePage):
    URL_RELATIVE = "/dashboard"

    CONTENEUR = (By.ID, "dashboard")
    TITRE = (By.CSS_SELECTOR, "h1.dashboard-title")
    LIEN_CATALOGUE = (By.LINK_TEXT, "Catalogue")
    BOUTON_DECONNEXION = (By.ID, "logout")

    def est_affiche(self) -> bool:
        return self.est_present(self.CONTENEUR)

    def titre(self) -> str:
        return self.texte_de(self.TITRE)

    def ouvrir_catalogue(self):
        self.cliquer(self.LIEN_CATALOGUE)

        from pages.catalogue_page import CataloguePage

        return CataloguePage(self.driver, self.base_url)

    def se_deconnecter(self):
        self.cliquer(self.BOUTON_DECONNEXION)

        from pages.login_page import LoginPage

        return LoginPage(self.driver, self.base_url)
