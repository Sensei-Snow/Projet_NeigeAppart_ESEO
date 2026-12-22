'''
file:               utils.py
author:             Arthur RETAILLAUD
creation_date:      22/12/2026
update_date:        22/12/2026
description:        Fichier de fonctions utilitaires pour le projet NeigeAppart
'''

from datetime import datetime

def nombreJoursDansMois(annee, mois):
    if mois == 2:
        annee_bissextile = annee % 4 == 0 and (annee % 100 != 0 or annee % 400 == 0)
        return 29 if annee_bissextile else 28
    if mois in (4, 6, 9, 11):
        return 30
    return 31

def semaineSuivante(date_semaine):
    jour = date_semaine.day + 7
    mois = date_semaine.month
    annee = date_semaine.year

    if jour > nombreJoursDansMois(annee, mois):
        jour -= nombreJoursDansMois(annee, mois)
        mois += 1
        if mois > 12:
            mois = 1
            annee += 1

    return datetime(annee, mois, jour)

def tarifMois(appartement, mois):
    if mois in (12, 1, 2, 7, 8):
        saison = "haute"
    elif mois in (6, 9):
        saison = "moyenne"
    else:
        saison = "basse"

    return appartement[f"prix_{saison}_saison"]

def calculerPrixReservation(appartement, date_debut, date_fin):
    prix_total = 0
    date_semaine = date_debut

    while date_semaine < date_fin:
        prix_semaine = tarifMois(appartement, date_semaine.month)
        if date_semaine.day + 6 > nombreJoursDansMois(
            date_semaine.year, date_semaine.month
        ):
            mois_suivant = date_semaine.month + 1
            annee_suivante = date_semaine.year
            if mois_suivant > 12:
                mois_suivant = 1
                annee_suivante += 1
            prix_mois_suivant = tarifMois(appartement, mois_suivant)
            prix_semaine = max(prix_semaine, prix_mois_suivant)

        prix_total += prix_semaine
        date_semaine = semaineSuivante(date_semaine)

    return prix_total