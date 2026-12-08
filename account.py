'''
file:               account.py
author:             Arthur RETAILLAUD
creation_date:      03/12/2026
update_date:        03/12/2026
description:        Fichier pour gérer les comptes utilisateurs
'''

import json

def create_account(name, first_name, born_date, address, email, login, password):
    born_day = born_date[0:2]
    born_month = born_date[3:5]
    born_year = born_date[6:10]

    with open("data/accounts.json", "r") as json_file:
        data = json.load(json_file)
        data[login] = {
            "name": name,
            "first_name": first_name,
            "born_date": born_date,
            "born_day": born_day,
            "born_month": born_month,
            "born_year": born_year,
            "address": address,
            "email": email,
            "password": password
        }

    with open("data/accounts.json", "w") as json_file:
        json.dump(data, json_file, indent=4)

def rechercherCompteLogin(login):
    with open("data/accounts.json", "r") as json_file:
        data = json.load(json_file)
        if login in data:
            return True
        else:
            return False

def rechercherCompte(login, password):
    with open("data/accounts.json", "r") as json_file:
        data = json.load(json_file)
        if login in data and data[login]["password"] == password:
            return True
        else:
            return False