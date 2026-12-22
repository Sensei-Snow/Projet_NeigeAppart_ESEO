'''
file:               UtilsTest.py
author:             Arthur RETAILLAUD
creation_date:      22/12/2026
update_date:        22/12/2026
description:        FICHIER DE TESTS - Tests unitaires pour les fonctions de utils
'''

import unittest
from datetime import datetime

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

from utils import calculerPrixReservation

class TestCalculPrixReservation(unittest.TestCase):
    def setUp(self):
        self.appartement = {
            "prix_basse_saison": 700,
            "prix_moyenne_saison": 800,
            "prix_haute_saison": 900,
        }

    def testCalculPrixSaison1(self):
        prix = calculerPrixReservation(self.appartement, datetime(2026, 5, 30), datetime(2026, 6, 13))
        self.assertEqual(prix, 1600)

    def testCalculPrixSaison2(self):
        prix = calculerPrixReservation(self.appartement, datetime(2026, 9, 5), datetime(2026, 9, 12))
        self.assertEqual(prix, 800)

    def testCalculPrixSaison3(self):
        prix = calculerPrixReservation(self.appartement, datetime(2027, 2, 6), datetime(2027, 2, 13))
        self.assertEqual(prix, 900)

    def testCalculPrixSaison4(self):
        prix = calculerPrixReservation(self.appartement, datetime(2028, 2, 26), datetime(2028, 3, 11))
        self.assertEqual(prix, 1600)


if __name__ == "__main__":
    unittest.main()
