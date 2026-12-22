'''
file:               reservation.py
author:             Arthur RETAILLAUD
creation_date:      21/12/2026
update_date:        21/12/2026
description:        Fichier pour gérer les réservations
'''

import json
from datetime import datetime

def creerReservation(user_id, appartement_id, start_date, end_date, prix_total):
    in_date = datetime.strptime(start_date, "%d/%m/%Y")
    in_day = in_date.strftime("%d")
    in_month = in_date.strftime("%m")
    in_year = in_date.strftime("%Y")

    out_date = datetime.strptime(end_date, "%d/%m/%Y")
    out_day = out_date.strftime("%d")
    out_month = out_date.strftime("%m")
    out_year = out_date.strftime("%Y")

    with open("data/reservations.json", "r") as json_file:
        data = json.load(json_file)
        data[str(len(data) + 1)] = {
            "user_id": user_id,
            "appartement_id": appartement_id,
            "in_date": start_date,
            "in_day": in_day,
            "in_month": in_month,
            "in_year": in_year,
            "out_date": end_date,
            "out_day": out_day,
            "out_month": out_month,
            "out_year": out_year,
            "prix_total": prix_total
        }

    with open("data/reservations.json", "w") as json_file:
        json.dump(data, json_file, indent=4)