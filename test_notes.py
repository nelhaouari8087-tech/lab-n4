import unittest
from unittest import mock

import notes


def simuler_saisie(valeurs):
    with mock.patch("builtins.input", side_effect=valeurs):
        with mock.patch("builtins.print"):
            return notes.collecter_notes()


class CollecteTest(unittest.TestCase):
    def test_mot_de_sortie(self):
        self.assertEqual(simuler_saisie(["15", "8", "STOP"]), [15, 8])

    def test_valeurs_refusees(self):
        valeurs = ["abc", "25", "-1", "", "12,5", "stop"]
        self.assertEqual(simuler_saisie(valeurs), [12.5])

    def test_capacite_maximale(self):
        valeurs = ["10"] * (notes.CAPACITE + 5)
        self.assertEqual(len(simuler_saisie(valeurs)), notes.CAPACITE)


class BilanTest(unittest.TestCase):
    def test_paliers(self):
        cas = [
            (9.99, "Insuffisant"),
            (10, "Passable"),
            (12, "Assez bien"),
            (14, "Bien"),
            (16, "Très bien"),
        ]
        for moyenne, libelle in cas:
            with self.subTest(moyenne=moyenne):
                self.assertEqual(notes.attribuer_mention(moyenne), libelle)

    def test_jauge(self):
        self.assertEqual(notes.dessiner_jauge(0), "░" * 20)
        self.assertEqual(notes.dessiner_jauge(20), "█" * 20)
        self.assertEqual(len(notes.dessiner_jauge(12.5)), 20)


if __name__ == "__main__":
    unittest.main()
