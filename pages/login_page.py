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

        # Apres la soumission, le serveur redirige vers /dashboard ou re-affiche
        # le formulaire avec une erreur. On attend explicitement que l'un des deux
        # etats soit atteint : sans cette attente, current_url vaut encore /login
        # pendant la navigation et un login valide passerait pour un echec. Le bug
        # ne se voyait pas en local (machine rapide) mais sortait en CI sous charge.
        self.attente.until(
            lambda d: "/dashboard" in d.current_url or d.find_elements(*self.MESSAGE_ERREUR)
        )

        # Import local : DashboardPage importe lui aussi LoginPage
        # (pour la deconnexion), un import en tete creerait un cycle.
        from pages.dashboard_page import DashboardPage

        if "/dashboard" in self.driver.current_url:
            return DashboardPage(self.driver, self.base_url)
        return self

    def message_erreur(self) -> str:
        """Message d'erreur affiche. Attend son apparition : a utiliser quand on
        s'attend a un refus."""
        return self.texte_de(self.MESSAGE_ERREUR)

    def message_erreur_eventuel(self) -> str | None:
        """Message d'erreur s'il y en a un, sans attendre ni lever.

        Sert aux diagnostics : un message d'echec ne doit jamais masquer la vraie
        cause derriere un TimeoutException de sa propre lecture.
        """
        elements = self.driver.find_elements(*self.MESSAGE_ERREUR)
        return elements[0].text if elements else None

    def formulaire_est_affiche(self) -> bool:
        return self.est_present(self.CHAMP_EMAIL) and self.est_present(self.BOUTON_CONNEXION)
