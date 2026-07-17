"""Fixtures partagees par toute la suite de tests.

Charge la configuration depuis .env (voir .env.example) afin qu'aucun test
n'ait besoin de connaitre une URL ou un identifiant en dur.
"""

import os

import pytest
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions

load_dotenv()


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
