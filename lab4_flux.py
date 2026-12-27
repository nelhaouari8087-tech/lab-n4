NOTE_MINIMALE = 10
MOT_DE_SORTIE = "stop"

saisie = input("Entrez la note de l'étudiant : ")
try:
    resultat = float(saisie)
except ValueError:
    print("Saisie invalide.")
else:
    if resultat < 0 or resultat > 20 or resultat != resultat:
        print("La note doit être entre 0 et 20.")
    else:
        print("Admis" if resultat >= NOTE_MINIMALE else "Refusé")

while True:
    texte = input("Tapez un message (ou 'stop' pour quitter) : ").strip()
    if texte.lower() == MOT_DE_SORTIE:
        break
    if texte:
        print(f"Vous avez saisi : {texte}")
print("Boucle terminée, mot-clé détecté.")

numero = 1
while numero <= 5:
    print(f"Nombre {numero}")
    numero += 1

pairs = [valeur for valeur in range(0, 10, 2)]
compte_a_rebours = [valeur for valeur in range(10, 0, -1)]
print(f"De 2 en 2  : {pairs}")
print(f"Décroissant : {compte_a_rebours}")

corbeille = ("pomme", "banane", "cerise")
for rang, nom in enumerate(corbeille, 1):
    print(f"{rang} → {nom}")
