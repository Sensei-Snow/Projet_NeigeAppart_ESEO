'''
file:               main.py
author:             Arthur RETAILLAUD
creation_date:      03/12/2026
update_date:        21/12/2026
description:        Fichier principal du projet NeigeAppart
'''

from account import *
from appartements import *

def main():
    print("\n********************************************************************")
    print("Bienvenue sur notre site de locations d'appartements à la montagne !")

    #------------------------------------------------------------------------------------------------------------------- Création ou connexion à un compte utilisateur
    connected = False

    while not connected:
        answer = input("\nPremière visite ou connexion à votre compte ?\n1 - Création de compte\n2 - Connexion\n3 - Quitter l'application\n")

        #-------------------- Création d'un compte locataire
        if answer == "1":
            print("Création d'un compte locataire")

            # Nom
            name = input("Votre nom : ")

            # Prénom
            first_name = input("Votre prénom : ")

            # Date de naissance
            while True:
                born_date = input("Votre date de naissance (JJ/MM/AAAA) : ")
                parties_date = born_date.split("/")
                if len(parties_date) != 3 or len(parties_date[0]) != 2 or len(parties_date[1]) != 2 or len(parties_date[2]) != 4 or not parties_date[0].isdigit() or not parties_date[1].isdigit() or not parties_date[2].isdigit():
                    print("Format invalide. Saisissez une date au format JJ/MM/AAAA.")
                    continue

                annee_actuelle = 2026 ; mois_actuel = 12 ; jour_actuel = 21
                annee_naissance = int(parties_date[2]) ; mois_naissance = int(parties_date[1]) ; jour_naissance = int(parties_date[0])

                if mois_naissance < 1 or mois_naissance > 12:
                    print("Date de naissance invalide ou non crédible.")
                    continue

                jours_par_mois = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
                if annee_naissance % 400 == 0 or (annee_naissance % 4 == 0 and annee_naissance % 100 != 0):
                    jours_par_mois[1] = 29

                if jour_naissance < 1 or jour_naissance > jours_par_mois[mois_naissance - 1]:
                    print("Date de naissance invalide ou non crédible.")
                    continue

                age = annee_actuelle - annee_naissance
                if mois_naissance > mois_actuel or (mois_naissance == mois_actuel and jour_naissance > jour_actuel):
                    age -= 1

                if annee_naissance < 1900 or annee_naissance > annee_actuelle or age < 0 or age > 120:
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
                break

            # Creation du compte
            createAccount(name, first_name, born_date, address, email, login, password)
            print(f"Bienvenue {first_name} {name} !")

            break

        #-------------------- Connexion à un compte locataire
        elif answer == "2":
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

            pass

        #-------------------- Quitter l'application
        elif answer == "3":
            print("Au revoir et à bientôt !")
            exit()

        else:
            print("Choix invalide. Veuillez réessayer.")

    #------------------------------------------------------------------------------------------------------------------- Proposition d'un appartement à louer
    while True:
        type_appartement = input("\nQuel type d'appartement cherchez-vous ?\n1 - T1\n2 - T2\n3 - T3\n4 - T4\n5 - T5\n")

        if type_appartement == "1":
            type_appartement = "T1"
        elif type_appartement == "2":
            type_appartement = "T2"
        elif type_appartement == "3":
            type_appartement = "T3"
        elif type_appartement == "4":
            type_appartement = "T4"
        elif type_appartement == "5":
            type_appartement = "T5"
        else:
            print("Choix invalide. Veuillez réessayer.")
            continue

        appartements_proposes = proposerAppartements(type_appartement)

        if appartements_proposes.estVide():
            print(f"Aucun appartement de type {type_appartement} n'est disponible pour le moment.")
        else:
            for appartement in appartements_proposes.valeurs:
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

if __name__ == "__main__":
    main()