'''
file:               AppartementTest.py
author:             Arthur RETAILLAUD
creation_date:      22/12/2026
update_date:        22/12/2026
description:        FICHIER DE TESTS - Tests unitaires pour la proposition d'appartements
'''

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
#------START - Utilisation de l'IA

from appartement import proposerAppartements

class TestAppartement(unittest.TestCase):
    def testProposerAppartementsMultiples(self):
        appartements = proposerAppartements("T2")

        self.assertEqual(appartements.nombreDelements(), 5)
        self.assertEqual(
            sorted(appartement["id"] for appartement in appartements.valeurs),
            [1, 3, 5, 13, 14],
        )
        self.assertTrue(
            all(appartement["type"] == "T2" for appartement in appartements.valeurs)
        )

    def testProposerAppartementUnique(self):
        appartements = proposerAppartements("T5")

        self.assertEqual(appartements.nombreDelements(), 1)
        self.assertEqual(appartements.lireSommet()["id"], 8)
        self.assertEqual(appartements.lireSommet()["type"], "T5")

    def testProposerAppartementsErreur(self):
        appartements = proposerAppartements("T99")

        self.assertTrue(appartements.estVide())
        self.assertEqual(appartements.nombreDelements(), 0)

if __name__ == "__main__":
    unittest.main()