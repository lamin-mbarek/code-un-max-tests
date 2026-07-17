# Application de demo — Code un max

Mini-plateforme Flask fournie avec le module, servant de cible aux tests.

## Lancement

```bash
python -m app.server
```

L'application ecoute par defaut sur **http://localhost:8000**.

| Variable | Defaut | Description |
|---|---|---|
| `PORT` | `8000` | Port du serveur |
| `BASE_URL` | `http://localhost:8000` | URL utilisee par les tests |

## Comptes de test

| Email | Mot de passe |
|---|---|
| `eleve.test@codeunmax.fr` | `Test1234!` |
| `apprenant@codeunmax.fr` | `MotDePasse123` |
| `eleve@codeunmax.fr` | `Test1234!` |

## Routes

- `/login` — formulaire de connexion (`#email`, `#password`, `#submit`, `.alert-error`)
- `/dashboard` — tableau de bord (`#dashboard`, `h1.dashboard-title`, `#logout`)
- `/catalogue` — liste des cours (`.cours-card`, `.cours-titre`)
- `/cours/<id>/inscription` — formulaire d'inscription (`#nom`, `#motivation`, `.alert-success`)
- `DELETE /api/users?email=...` — suppression d'un compte de test (204)

## Modules de logique metier

- `validation.py` — `email_valide()` : teste par les tests unitaires (TEST-1)
- `inscription.py` — `inscrire_cours_payant()` : appelle l'API de paiement externe,
  mockee dans les tests (TEST-7) ; `supprimer_compte()` sert au teardown des fixtures
- `tarification.py` — `prix_inscription()` : remise de fidelite, ecrite en TDD (TEST-9)
