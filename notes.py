SEUIL_ADMISSION = 10
BAREME = 20
CAPACITE = 10

PALIERS = (
    (16, "Très bien"),
    (14, "Bien"),
    (12, "Assez bien"),
    (SEUIL_ADMISSION, "Passable"),
)


def lire_valeur(texte):
    try:
        valeur = float(texte)
    except ValueError:
        print("  Valeur incorrecte, merci d'entrer un nombre.")
        return None
    if 0 <= valeur <= BAREME:
        return valeur
    print(f"  La note doit être entre 0 et {BAREME}.")
    return None


def collecter_notes():
    releve = []
    while len(releve) < CAPACITE:
        texte = input("Entrez une note ou 'stop' : ")
        texte = texte.strip().replace(",", ".")
        if texte.lower() == "stop":
            return releve
        valeur = lire_valeur(texte)
        if valeur is not None:
            releve.append(valeur)
    print(f"Maximum de {CAPACITE} notes atteint.")
    return releve


def attribuer_mention(moyenne):
    for minimum, libelle in PALIERS:
        if moyenne >= minimum:
            return libelle
    return "Insuffisant"


def dessiner_jauge(valeur):
    remplis = int(valeur)
    return ("█" * remplis).ljust(BAREME, "░")


def presenter_resultats(releve):
    print()
    for rang, valeur in enumerate(releve, 1):
        decision = "Admis" if valeur >= SEUIL_ADMISSION else "Refusé"
        jauge = dessiner_jauge(valeur)
        print(f"Étudiant {rang:>2}  {jauge}  {valeur:>5.2f}  {decision}")

    moyenne = sum(releve) / len(releve)
    reussites = len([v for v in releve if v >= SEUIL_ADMISSION])

    print()
    print(f"Moyenne : {moyenne:.2f} / {BAREME} → "
          f"{attribuer_mention(moyenne)}")
    print(f"Admis   : {reussites} sur {len(releve)}")
    print(f"Min/max : {min(releve):g} / {max(releve):g}")


def main():
    print("=== Bilan des notes ===")
    releve = collecter_notes()
    if not releve:
        print("Aucune note saisie.")
        return
    presenter_resultats(releve)


if __name__ == "__main__":
    main()
