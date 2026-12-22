'''
file:               lib/Pile.py
author:             Arthur RETAILLAUD
creation_date:      21/12/2026
update_date:        21/12/2026
description:        Fichier pour gérer les piles (LIFO)
'''

class Pile:
    def __init__(self, capacite):
        self.valeurs = []
        self.capacite = capacite

    def estVide(self):
        return self.valeurs == []

    def nombreDelements(self):
        return len(self.valeurs)

    def lireSommet(self) :
        if self.estVide() == False :
            if self.nombreDelements() == 1 :
                return self.valeurs[0]
            else :
                return self.valeurs[-1]

    def estPleine(self):
        return self.nombreDelements() == self.capacite

    def empiler(self, valeur):
        if not self.estPleine():
            self.valeurs.append(valeur)
        else:
            print("Ajout impossible. Pile pleine")

    def depiler(self):
        if not self.estVide():
            return self.valeurs.pop()
        else:
            print("Suppression impossible. Pile vide")
            return "aucune"

    def __str__(self):
        ch = ''
        for x in self.valeurs:
            ch = "|\t" + str(x) + "\t|" + "\n" + ch
        ch = "\nEtat de la pile:\n" + ch
        return ch