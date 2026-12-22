'''
file:               ClientTest.py
author:             Arthur RETAILLAUD
creation_date:      21/12/2026
update_date:        22/12/2026
description:        FICHIER DE TESTS - Tests unitaires pour les fonctions de création et de connexion de comptes utilisateurs
'''

import json
import unittest
from account import createAccount, rechercherCompte, rechercherCompteLogin

class TestCompte(unittest.TestCase):
    def loadJson(self):
        with open("data/accounts.json", "r") as fichier:
            self.comptes = json.load(fichier)

    def saveJson(self):
        with open("data/accounts.json", "w") as fichier:
            json.dump(self.comptes, fichier, indent=4)

    def testCreationCompte(self):
        createAccount(
            "Dupont",
            "Jean",
            "01/01/1990",
            "1 rue des Alpes",
            "jean@example.com",
            "test_unittest",
            "motdepasse",
        )

        self.assertTrue(rechercherCompteLogin("test_unittest"))

    def testCreationCompteDateNaissanceInvalide(self):
        with self.assertRaises(ValueError):
            createAccount(
                "Dupont",
                "Jean",
                "31/02/1990",
                "1 rue des Alpes",
                "jean@example.com",
                "test_date_invalide",
                "motdepasse",
            )

    def testConnexionCompte(self):
        createAccount(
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

    def testConnexionCompteIdentifiantsErrones(self):
        self.assertFalse(rechercherCompte("login_inexistant", "motdepasse"))
        self.assertFalse(rechercherCompte("test_unittest", "incorrect"))


if __name__ == "__main__":
    unittest.main()