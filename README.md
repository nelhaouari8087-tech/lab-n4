# Lab 4 : le contrôle du flux

Ce dépôt met en pratique les conditions et les boucles de Python, puis les réunit dans un bilan de notes affiché dans le terminal.

## Les programmes

- `lab4_flux.py` : validation d'une note, boucle `while` avec mot de sortie, `range()` et `enumerate()`.
- `notes.py` : saisie de 10 notes au maximum, jauges, moyenne, mention, nombre d'admis, minimum et maximum.
- `test_notes.py` : tests unitaires de la saisie, des mentions et des jauges.
- `.github/workflows/tests.yml` : exécute les tests à chaque `push`.

## Exécution

Python 3.8 ou plus récent est nécessaire.

```bash
python lab4_flux.py
python notes.py
```

## Déroulement de la saisie

```mermaid
flowchart TD
    A{Moins de 10 notes ?} -- non --> R[Afficher le bilan]
    A -- oui --> B[Lire une entrée]
    B --> C{stop ?}
    C -- oui --> R
    C -- non --> D{Note valide, de 0 à 20 ?}
    D -- non --> E[Afficher une erreur] --> A
    D -- oui --> F[Enregistrer la note] --> A
```

Si aucune note n'est saisie, le programme l'indique à la place du bilan.

## Barème des mentions

| Moyenne | Mention |
|---|---|
| à partir de 16 | Très bien |
| de 14 à moins de 16 | Bien |
| de 12 à moins de 14 | Assez bien |
| de 10 à moins de 12 | Passable |
| moins de 10 | Insuffisant |

## Exemple

![Exemple de bilan](assets/notes.svg)

## Tests

```bash
python -m unittest -v
```

Les 5 tests couvrent l'arrêt avec `stop`, les entrées refusées, la limite de 10 notes, les mentions et les jauges.

## À retenir

- `break` sort d'une boucle.
- `return` permet de quitter une fonction depuis une boucle.
- `enumerate()` numérote les éléments sans compteur manuel.
- Une expression conditionnelle choisit entre deux valeurs sur une ligne.
