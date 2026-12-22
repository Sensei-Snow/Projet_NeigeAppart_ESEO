'''
file:               lib/File.py
author:             Arthur RETAILLAUD
creation_date:      21/12/2026
update_date:        21/12/2026
description:        Fichier pour gérer les files (FIFO)
'''

class File:
    def __init__(self, capacite):
        self.valeurs = []
        self.capacite = capacite

    def estVide(self):
        if self.nombreDelements() == 0:
            return True
        else:
            return False

    def nombreDelements(self):
        return len(self.valeurs)

    def recupererPremier(self) :
        if self.estVide() == False :
            return self.valeurs[0]
        else:
            return None

    def estPleine(self):
        return self.nombreDelements() == self.capacite

    def ajouter(self, valeur):
        if not self.estPleine():
            self.valeurs.append(valeur)
        else:
            print("Ajout impossible. File pleine")

    def enlever(self):
        if not self.estVide():
            return self.valeurs.pop(0)
        else:
            print("Suppression impossible. File vide")
            return "aucune"

    def __str__(self):
        etat = "--".join(str(valeur) for valeur in self.valeurs)
        return "Etat de la file:\n" + (f"-{etat}-" if etat else "")