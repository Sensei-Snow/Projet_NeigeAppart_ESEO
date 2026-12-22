'''
file:               ClientTest.py
author:             Arthur RETAILLAUD
creation_date:      21/12/2026
update_date:        22/12/2026
description:        FICHIER DE TESTS - Tests unitaires pour les fonctions de création et de connexion de comptes utilisateurs
'''

import json
import unittest

#------START - Utilisation de l'IA
'''
Description :       Permet d'importer les modules nécessaires pour les tests unitaires en gardant les fichiers de tests dans un dossier dédié
Modèle utilisé :    GPT-6 Luna
Effort :            Medium
Date :              22/12/2026
'''
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
#------END - Utilisation de l'IA

from account import creerCompte, rechercherCompte, rechercherCompteLogin

class TestCompte(unittest.TestCase):
    def loadJson(self):
        with open("data/accounts.json", "r") as fichier:
            self.comptes = json.load(fichier)

    def saveJson(self):
        with open("data/accounts.json", "w") as fichier:
            json.dump(self.comptes, fichier, indent=4)

    def testCreerCompte(self):
        creerCompte(
            "Dupont",
            "Jean",
            "01/01/1990",
            "1 rue des Alpes",
            "jean@example.com",
            "test_unittest",
            "motdepasse",
        )

        self.assertTrue(rechercherCompteLogin("test_unittest"))

    def testCreerCompteErreur(self):
        with self.assertRaises(ValueError):
            creerCompte(
                "Dupont",
                "Jean",
                "31/02/1990",
                "1 rue des Alpes",
                "jean@example.com",
                "test_date_invalide",
                "motdepasse",
            )

    def testRechercherCompte(self):
        creerCompte(
            "Dupont",
            "Jean",
            "01/01/1990",
            "1 rue des Alpes",
            "jean@example.com",
            "test_unittest",
            "motdepasse",
        )

        self.assertTrue(rechercherCompte("test_unittest", "motdepasse"))
        self.assertFalse(rechercherCompte("test_unittest", "incorrect"))

    def testRechercherCompteErreur(self):
        self.assertFalse(rechercherCompte("login_inexistant", "motdepasse"))
        self.assertFalse(rechercherCompte("test_unittest", "incorrect"))


if __name__ == "__main__":
    unittest.main()