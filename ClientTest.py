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


if __name__ == "__main__":
    unittest.main()