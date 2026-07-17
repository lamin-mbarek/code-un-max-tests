"""Fixtures partagees par toute la suite de tests.

Charge la configuration depuis .env (voir .env.example) afin qu'aucun test
n'ait besoin de connaitre une URL ou un identifiant en dur.
"""

import os
import uuid

import pytest
from dotenv import load_dotenv
from faker import Faker
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions

from app.inscription import supprimer_compte
from pages import DashboardPage, LoginPage

load_dotenv()

# Graine fixe : deux executions de la suite generent les memes noms, ce qui rend
# un echec reproductible. L'unicite des emails est assuree separement par un uuid.
GRAINE_FAKER = 20260717


def _headless_actif() -> bool:
    """HEADLESS=0 (ou false/no) ouvre une vraie fenetre pour deboguer en local."""
    return os.getenv("HEADLESS", "1").strip().lower() not in {"0", "false", "no"}


@pytest.fixture(scope="session")
def base_url() -> str:
    """URL de la plateforme sous test, surchargeable par la CI."""
    return os.getenv("BASE_URL", "http://localhost:8000")


@pytest.fixture
def driver():
    """Fournit un navigateur Chrome et garantit sa fermeture, meme si le test echoue."""
    options = ChromeOptions()
    if _headless_actif():
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-gpu")

    navigateur = webdriver.Chrome(options=options)
    try:
        yield navigateur
    finally:
        # Dans la fixture et non dans le test : sinon un test qui echoue
        # laisse un processus Chrome ouvert derriere lui.
        navigateur.quit()


@pytest.fixture
def donnees_apprenant() -> dict[str, str]:
    """Genere un apprenant francais, sans aucun effet de bord.

    Scope function : chaque test repart d'un apprenant neuf.
    Utilisee par les tests unitaires et mockes, qui ne doivent toucher ni le
    reseau ni la base.
    """
    fake = Faker("fr_FR")
    Faker.seed(GRAINE_FAKER)

    # L'uuid evite l'erreur 'email deja utilise' quand la suite est relancee
    # deux fois de suite, ou quand xdist execute plusieurs tests en parallele.
    email = f"{fake.user_name()}.{uuid.uuid4().hex[:8]}@codeunmax.fr"
    return {
        "nom": fake.name(),
        "email": email,
        "mot_de_passe": fake.password(length=12),
    }


@pytest.fixture
def apprenant(donnees_apprenant) -> dict[str, str]:
    """Apprenant destine aux parcours E2E, avec nettoyage du compte apres le test.

    Le teardown (apres le yield) supprime le compte cree pour qu'un test ne
    pollue pas le suivant.
    """
    yield donnees_apprenant
    supprimer_compte(donnees_apprenant["email"])


@pytest.fixture
def compte_de_test() -> tuple[str, str]:
    """Identifiants du compte de service, definis en un seul endroit (.env)."""
    return (
        os.getenv("TEST_EMAIL", "eleve.test@codeunmax.fr"),
        os.getenv("TEST_PASSWORD", "Test1234!"),
    )


@pytest.fixture
def session_connectee(driver, base_url, compte_de_test) -> DashboardPage:
    """Livre un DashboardPage deja authentifie.

    Les tests qui partent du tableau de bord (catalogue, inscription,
    deconnexion) consomment cette fixture au lieu de rejouer le login.
    """
    email, mot_de_passe = compte_de_test
    page_login = LoginPage(driver, base_url).ouvrir()
    page = page_login.login(email, mot_de_passe)

    if not isinstance(page, DashboardPage):
        # Echec du login prealable : on le signale explicitement plutot que de
        # laisser le test consommateur echouer sur un symptome trompeur.
        pytest.fail(
            f"Le login prealable a echoue pour {email!r} : "
            f"{page_login.message_erreur()!r}"
        )
    return page
