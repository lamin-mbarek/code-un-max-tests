"""Page Object de l'ecran de connexion."""

from __future__ import annotations

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class LoginPage(BasePage):
    URL_RELATIVE = "/login"

    CHAMP_EMAIL = (By.ID, "email")
    CHAMP_MOT_DE_PASSE = (By.ID, "password")
    BOUTON_CONNEXION = (By.ID, "submit")
    MESSAGE_ERREUR = (By.CSS_SELECTOR, ".alert-error")

    def login(self, email: str, mot_de_passe: str):
        """Soumet le formulaire et renvoie la page d'arrivee.

        Renvoie un DashboardPage si la connexion aboutit, sinon se renvoie
        elle-meme : le test n'a plus qu'a verifier le type obtenu.
        """
        self.saisir(self.CHAMP_EMAIL, email)
        self.saisir(self.CHAMP_MOT_DE_PASSE, mot_de_passe)
        self.cliquer(self.BOUTON_CONNEXION)

        # Import local : DashboardPage importe lui aussi LoginPage
        # (pour la deconnexion), un import en tete creerait un cycle.
        from pages.dashboard_page import DashboardPage

        if "/dashboard" in self.driver.current_url:
            return DashboardPage(self.driver, self.base_url)
        return self

    def message_erreur(self) -> str:
        return self.texte_de(self.MESSAGE_ERREUR)

    def formulaire_est_affiche(self) -> bool:
        return self.est_present(self.CHAMP_EMAIL) and self.est_present(self.BOUTON_CONNEXION)
