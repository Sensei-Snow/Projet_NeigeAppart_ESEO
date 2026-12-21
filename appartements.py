'''
file:               appartements.py
author:             Arthur RETAILLAUD
creation_date:      21/12/2026
update_date:        21/12/2026
description:        Fichier pour gérer les appartements
'''

import json

from Pile import Pile

def proposerAppartements(type_appartement):
    with open("data/appartements.json", "r", encoding="utf-8") as fichier:
        appartements = json.load(fichier)

    appartements_proposes = Pile(len(appartements))

    for appartement in appartements.values():
        if appartement["type"] == type_appartement:
            #print(appartement)
            appartements_proposes.empiler(appartement)

    return appartements_proposes
