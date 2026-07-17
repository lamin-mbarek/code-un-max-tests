def email_valide(adresse: str) -> bool:
    """Verifie qu'une adresse e-mail est bien formee."""
    if not adresse or "@" not in adresse:
        return False
    if adresse.count("@") != 1:
        return False
    local, _, domaine = adresse.partition("@")
    if not local or not domaine:
        return False
    if local.startswith(".") or local.endswith("."):
        return False
    if domaine.startswith(".") or domaine.endswith("."):
        return False
    if ".." in local or ".." in domaine:
        return False
    return "." in domaine
