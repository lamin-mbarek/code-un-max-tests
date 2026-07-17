"""Page Object Model de la plateforme Code un max."""

from pages.base_page import BasePage
from pages.catalogue_page import CataloguePage
from pages.dashboard_page import DashboardPage
from pages.inscription_page import InscriptionPage
from pages.login_page import LoginPage

__all__ = [
    "BasePage",
    "CataloguePage",
    "DashboardPage",
    "InscriptionPage",
    "LoginPage",
]
