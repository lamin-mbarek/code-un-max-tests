"""Page Object du formulaire d'inscription a un cours."""

from __future__ import annotations

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class InscriptionPage(BasePage):
    # Page atteinte par un clic depuis le catalogue ; l'URL par defaut ne sert
    # qu'a pouvoir l'ouvrir directement.
    URL_RELATIVE = "/cours/python-avance/inscription"

    TITRE = (By.CSS_SELECTOR, "h1")
    CHAMP_NOM = (By.ID, "nom")
    CHAMP_MOTIVATION = (By.ID, "motivation")
    BOUTON_VALIDER = (By.CSS_SELECTOR, "button[type='submit']")
    MESSAGE_CONFIRMATION = (By.CSS_SELECTOR, ".alert-success")

    def titre(self) -> str:
        return self.texte_de(self.TITRE)

    def remplir_et_valider(self, nom: str, motivation: str):
        self.saisir(self.CHAMP_NOM, nom)
        self.saisir(self.CHAMP_MOTIVATION, motivation)
        self.cliquer(self.BOUTON_VALIDER)
        return self

    def confirmation_est_affichee(self) -> bool:
        return self.est_present(self.MESSAGE_CONFIRMATION)

    def message_confirmation(self) -> str:
        return self.texte_de(self.MESSAGE_CONFIRMATION)
