# Code un max — Suite de tests automatisés

Suite de tests automatisés de la plateforme de cours en ligne **Code un max**, réalisée dans le cadre du projet fil rouge (tickets TEST-1 à TEST-13).

La suite couvre les parcours clés de la plateforme (connexion, catalogue, inscription, tableau de bord) avec des tests unitaires en TDD, des tests d'intégration mockés et des tests E2E Selenium structurés en Page Object Model, exécutés en parallèle sur Chrome et Firefox, le tout intégré à un pipeline GitHub Actions.

## Prérequis

- **Python 3.11+** (développé et validé sur 3.12)
- **Git**
- **Google Chrome** et **Mozilla Firefox** (les tests E2E tournent sur les deux)

Aucun driver à installer : Selenium Manager télécharge automatiquement chromedriver et geckodriver.

## Cloner

```bash
git clone <url-du-depot>
cd lamin-mbarek
```

## Installer

```bash
python -m venv .venv

source .venv/bin/activate          # Linux/macOS
# .venv\Scripts\Activate.ps1       # Windows PowerShell

pip install -r requirements.txt

cp .env.example .env               # Linux/macOS
# copy .env.example .env           # Windows
```

Le fichier `.env` (non versionné) définit la configuration locale. Toutes les variables sont documentées dans [.env.example](.env.example) :

| Variable | Défaut | Rôle |
|---|---|---|
| `HEADLESS` | `1` | `0` ouvre une vraie fenêtre pour déboguer |
| `BROWSER` | `chrome,firefox` | Navigateurs joués par les E2E ; `chrome` seul accélère le débogage |
| `BASE_URL` | `http://localhost:8000` | URL de la plateforme sous test |
| `TEST_EMAIL` / `TEST_PASSWORD` | compte de démo | Compte utilisé par la fixture `session_connectee` |

## Démarrer l'application

Les tests E2E ont besoin de la plateforme. Dans un **terminal séparé** :

```bash
python -m app.server
```

Elle écoute sur `http://localhost:8000`. Voir [app/README.md](app/README.md) pour les routes et les comptes de test.

## Lancer les tests

```bash
pytest                    # toute la suite
pytest -n auto            # toute la suite en parallèle (plus rapide)
```

Sous-ensembles utiles :

```bash
pytest tests/unit tests/integration   # rapide : ni navigateur, ni serveur, ni réseau
pytest -m unit                        # via les markers
pytest -m e2e                         # E2E uniquement (serveur requis)
BROWSER=chrome pytest tests/e2e       # un seul navigateur, pour déboguer
```

Les tests s'exécutent dans un **ordre aléatoire** (pytest-randomly) : la graine est affichée en en-tête de chaque run. Pour retrouver un ordre fixe pendant un débogage : `pytest -p no:randomly`.

## Générer le rapport et la couverture

```bash
pytest --cov=app --cov-report=html --html=report.html --self-contained-html -n auto
```

C'est la commande utilisée en CI (voir [.github/workflows/ci.yml](.github/workflows/ci.yml)).

## Lire le rapport

- **Rapport de tests** : ouvrir [report.html](report.html) — le détail de chaque test, navigateur par navigateur.
- **Couverture** : ouvrir `htmlcov/index.html` (régénéré par la commande ci-dessus, non versionné).

À propos de la couverture : `app/server.py` est exclu de la mesure (voir [.coveragerc](.coveragerc)). Il est lancé par `python -m app.server` dans un **process séparé**, que coverage.py — qui instrumente le process pytest — ne peut pas voir ; il serait rapporté à 0 % à tort. Ses routes sont bel et bien couvertes, mais par les scénarios E2E pilotés via Selenium. La mesure porte donc sur le code métier réellement mesurable (`tarification.py`, `validation.py`, `inscription.py`), avec une **cible de 80 %** inscrite dans `.coveragerc` (`fail_under`) : la commande échoue sous ce seuil, en local comme en CI. La suite atteint actuellement **100 %** sur ce périmètre.

En CI, `report.html` et le dossier de couverture sont publiés en artefact téléchargeable depuis l'onglet **Actions** de chaque run.

## Pipeline CI

[.github/workflows/ci.yml](.github/workflows/ci.yml) se déclenche à chaque `push` et chaque `pull_request`, avec trois jobs :

1. **lint** — `ruff check .`
2. **unit_tests** — tests unitaires et mockés (rapides, sans navigateur)
3. **e2e_tests** — suite complète cross-browser, en parallèle. Enchaîné par `needs: unit_tests` pour ne pas gaspiller de minutes de navigateur si la logique métier est déjà cassée.

Le job E2E installe Chrome et Firefox, démarre la plateforme en tâche de fond puis attend que le port réponde, et publie les rapports avec `if: always()` — un rapport est surtout utile quand un test casse.

## Tests instables

**Aucun test n'est actuellement marqué `@pytest.mark.flaky`**, et c'est un choix assumé.

La suite a d'abord montré des échecs intermittents en parallèle. La tentation était d'ajouter un rerun ; l'instabilité venait en réalité d'un **vrai bug**, que le pipeline CI a révélé et que la machine de développement masquait.

`LoginPage.login()` lisait `driver.current_url` immédiatement après le clic sur le bouton de connexion, sans attendre la redirection. En local, la navigation était terminée avant la lecture. Sur le runner CI, avec quatre workers concurrents, elle ne l'était pas : l'URL valait encore `/login` et un login valide était pris pour un échec. Corrigé par une attente explicite de l'un des deux états stables possibles — la redirection vers `/dashboard`, ou l'apparition du message d'erreur.

Depuis cette correction, la suite passe en parallèle sans aucun filet de rattrapage (vérifié sur plusieurs exécutions consécutives). `pytest-rerunfailures` reste dans les dépendances, mais n'est appliqué à aucun test : un rerun masquerait la prochaine race condition au lieu de la révéler. Il ne sera ajouté que face à une instabilité réellement diagnostiquée et non corrigeable, avec la raison documentée à côté du marqueur.

La stabilité repose sur trois choix, pas sur des reruns : des **attentes explicites** partout (aucun `time.sleep` dans le projet), **aucun état partagé** entre tests (un driver par test, serveur sans état, emails suffixés d'un uuid), et un **ordre d'exécution aléatoire** (pytest-randomly) qui fait tomber toute dépendance cachée entre tests.

## Structure du projet

```
app/                    application de demo fournie (Flask) + logique metier
  tarification.py       regle de remise fidelite, developpee en TDD (TEST-9)
pages/                  Page Object Model
  base_page.py          mecanique Selenium commune, sans aucun locator
  login_page.py         un Page Object par ecran : seuls les locators changent
  ...
tests/unit/             tests unitaires (logique metier pure)
tests/integration/      tests mockes (API de paiement, suppression de compte)
tests/e2e/              tests end-to-end Selenium, cross-browser
conftest.py             fixtures partagees : driver, session_connectee, apprenant
pytest.ini              testpaths et markers
.coveragerc             perimetre et cible de couverture
.github/workflows/      pipeline CI
```
