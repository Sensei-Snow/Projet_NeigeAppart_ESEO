'''
file:               main.py
author:             Arthur RETAILLAUD
creation_date:      03/12/2026
update_date:        21/12/2026
description:        Fichier principal du projet NeigeAppart
'''

import json
from datetime import datetime
from account import creerCompte, rechercherCompte, rechercherCompteLogin
from appartement import proposerAppartements
from reservation import creerReservation
from utils import calculerPrixReservation

def main():
    print("\n********************************************************************")
    print("Bienvenue sur notre site de locations d'appartements à la montagne !")

    #------------------------------------------------------------------------------------------------------------------- Création ou connexion à un compte utilisateur
    connected = False

    while not connected:
        initial_choice = input("\nPremière visite ou connexion à votre compte ?\n1 - Création de compte\n2 - Connexion\n3 - Quitter l'application\n")

        #-------------------- Création d'un compte locataire
        if initial_choice == "1":
            print("Création d'un compte locataire")

            # Nom
            name = input("Votre nom : ")

            # Prénom
            first_name = input("Votre prénom : ")

            # Date de naissance
            while True:
                born_date = input("Votre date de naissance (JJ/MM/AAAA) : ")
                try:
                    date_naissance = datetime.strptime(born_date, "%d/%m/%Y")
                except ValueError:
                    print("Format invalide. Saisissez une date au format JJ/MM/AAAA.")
                    continue

                date_actuelle = datetime.now()
                if date_naissance > date_actuelle:
                    print("Date de naissance invalide ou non crédible.")
                    continue

                age = date_actuelle.year - date_naissance.year
                if (date_actuelle.month, date_actuelle.day) < (date_naissance.month, date_naissance.day):
                    age -= 1
                if age > 120:
                    print("Date de naissance invalide ou non crédible.")
                    continue

                if age < 18:
                    print("Vous devez être majeur pour créer un compte.")
                else:
                    break

            # Adresse
            address = input("Votre adresse : ")

            # Email
            while True:
                email = input("Votre email : ")
                parties_email = email.split("@")
                if len(parties_email) == 2 and parties_email[0] != "" and "." in parties_email[1] and not parties_email[1].startswith(".") and not parties_email[1].endswith(".") and " " not in email:
                    break
                else:
                    print("Adresse email invalide. Veuillez saisir une adresse au format nom@domaine.fr.")

            # Identifiant
            login = input("Votre identifiant : ")

            # Mot de passe
            password = input("Votre mot de passe : ")

            # Vérification si le compte existe déjà
            if rechercherCompteLogin(login):
                print("Ce compte existe déjà. Veuillez vous connecter.")
                continue

            # Creation du compte
            creerCompte(name, first_name, born_date, address, email, login, password)
            print(f"Bienvenue {first_name} {name} !")
            connected = True
            id_connected = login
            break

        #-------------------- Connexion à un compte locataire
        elif initial_choice == "2":
            print("Connexion à votre compte locataire")

            # Entrée de l'identifiant
            login = input("Saisissez votre identifiant : ")

            # Vérification si le compte existe
            if not rechercherCompteLogin(login):
                print("Ce compte n'existe pas. Veuillez créer un compte.")
                continue

            # Entrée du mot de passe (3 essais maximum)
            for i in range(3):
                password = input("Saisissez votre mot de passe : ")
                if rechercherCompte(login, password):
                    with open("data/accounts.json", "r") as json_file:
                        data = json.load(json_file)
                    print(f"Bienvenue {data[login]['first_name']} {data[login]['name']} !")
                    connected = True
                    id_connected = login
                    break
                else:
                    if 2 - i > 0:
                        print(f"Identifiant ou mot de passe incorrect. Il reste {2 - i} tentative(s).")
            else:
                print("Tentatives de connexion échouées. Veuillez réessayer plus tard.")

        #-------------------- Quitter l'application
        elif initial_choice == "3":
            print("Au revoir et à bientôt !")
            return

        else:
            print("Choix invalide. Veuillez réessayer.")

    #------------------------------------------------------------------------------------------------------------------- Proposition d'un appartement à louer
    while True:
        #-------------------- Saisie du type d'appartement et affichage
        # Saisie du type d'appartement recherché
        appartement_type_choice = input("\nQuel type d'appartement cherchez-vous ?\n1 - T1\n2 - T2\n3 - T3\n4 - T4\n5 - T5\n")

        if appartement_type_choice == "1":
            appartement_type_choice = "T1"
        elif appartement_type_choice == "2":
            appartement_type_choice = "T2"
        elif appartement_type_choice == "3":
            appartement_type_choice = "T3"
        elif appartement_type_choice == "4":
            appartement_type_choice = "T4"
        elif appartement_type_choice == "5":
            appartement_type_choice = "T5"
        else:
            print("Choix invalide. Veuillez réessayer.")
            continue

        # Enregistrement des appartements
        appartements_proposes = proposerAppartements(appartement_type_choice)
        id_list = []

        # Vérifiation si des appartements sont disponibles pour le type choisi
        if appartements_proposes.estVide():
            print(f"Aucun appartement de type {appartement_type_choice} n'est disponible pour le moment.")
            continue

        else:
            # Affichage des appartements proposés
            print(f"Voici les appartements de type {appartement_type_choice} disponibles :")
            for appartement in appartements_proposes.valeurs:
                id_list.append(str(appartement['id']))
                print("\n" + "=" * 60)
                print(f"{appartement['nom']} (référence : {appartement['id']})")
                print(f"Adresse : {appartement['numero']} {appartement['adresse']}, {appartement['code_postal']} {appartement['ville']}")
                print(f"Type : {appartement['type']}")
                print(f"Expositions : {', '.join(appartement['liste_expositions'])}")
                print(f"Surface habitable : {appartement['surface_habitable']} m²")
                print(f"Surface du balcon : {appartement['surface_balcon']} m²")
                print(f"Capacité maximale : {appartement['capacite_max']} personnes")
                print(f"Distance de la station : {appartement['distance_station']} km")
                print(f"Prix : {appartement['prix_basse_saison']} € en basse saison, {appartement['prix_moyenne_saison']} € en moyenne saison, {appartement['prix_haute_saison']} € en haute saison")

        break

    #-------------------- Saisie de l'ID de l'appartement
    while True:
        appartement_num_choice  = input("\nEntrez le numéro de référence de l'appartement que vous souhaitez louer : ")

        if not appartement_num_choice.isdigit():
            print("Veuillez entrer un numéro de référence valide.")
            continue

        if appartement_num_choice not in id_list:
            print("Numéro de référence invalide. Veuillez réessayer.")
            continue

        appartement_selectionne = None
        for appartement in appartements_proposes.valeurs:
            if str(appartement["id"]) == appartement_num_choice:
                appartement_selectionne = appartement
                break

        break

    #-------------------- Saisie des données de réservation
    while True:
        start_date = input("Entrez la date de début de la réservation (JJ/MM/AAAA) : ")
        end_date = input("Entrez la date de fin de la réservation (JJ/MM/AAAA) : ")

        try:
            start_date_obj = datetime.strptime(start_date, "%d/%m/%Y")
            end_date_obj = datetime.strptime(end_date, "%d/%m/%Y")

            if start_date_obj.weekday() != 5 or end_date_obj.weekday() != 5:
                print("Les dates de début et de fin doivent être des samedis. Veuillez réessayer.")
                continue

            if start_date_obj >= end_date_obj:
                print("La date de début doit être antérieure à la date de fin. Veuillez réessayer.")
                continue

            with open("data/reservations.json", "r") as json_file:
                reservations = json.load(json_file)

            conflit_reservation = False
            for reservation in reservations.values():
                meme_utilisateur = reservation["user_id"] == id_connected
                meme_appartement = reservation["appartement_id"] == appartement_num_choice
                if not meme_utilisateur and not meme_appartement:
                    continue

                reservation_start = datetime.strptime(reservation["in_date"], "%d/%m/%Y")
                reservation_end = datetime.strptime(reservation["out_date"], "%d/%m/%Y")
                if start_date_obj < reservation_end and reservation_start < end_date_obj:
                    if meme_utilisateur:
                        print("Vous avez déjà réservé un appartement sur cette période. Veuillez choisir d'autres dates.")
                    else:
                        print("Cet appartement est déjà réservé sur cette période. Veuillez choisir d'autres dates.")
                    conflit_reservation = True
                    break

            if conflit_reservation:
                continue

            break

        except ValueError:
            print("Format de date invalide. Veuillez saisir les dates au format JJ/MM/AAAA.")

    #-------------------- Création de la réservation
    prix_total = calculerPrixReservation(appartement_selectionne, start_date_obj, end_date_obj)
    print(f"\nPrix total de la réservation : {prix_total} €")

    creerReservation(id_connected, appartement_num_choice, start_date, end_date, prix_total)

if __name__ == "__main__":
    main()