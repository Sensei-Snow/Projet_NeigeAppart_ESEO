'''
file:               main.py
author:             Arthur RETAILLAUD
creation_date:      03/12/2026
update_date:        03/12/2026
description:        Fichier principal du projet NeigeAppart
'''

from account import *

def main():
    print("Bienvenue dans NeigeAppart !")
    while True:
        answer = input("Première visite ou connexion à votre compte ?\n1 - Création de compte\n2 - Connexion\n3 - Quitter l'application\n")

        if answer == "1":
            name = input("Votre nom : ")
            first_name = input("Votre prénom : ")
            born_date = input("Votre date de naissance (JJ/MM/AAAA) : ")
            address = input("Votre adresse : ")
            email = input("Votre email : ")
            login = input("Votre identifiant : ")
            password = input("Votre mot de passe : ")
            if rechercherCompteLogin(login):
                print("Ce compte existe déjà. Veuillez vous connecter.")
                break
            create_account(name, first_name, born_date, address, email, login, password)
            break
        elif answer == "2":
            # Logique pour se connecter
            pass
        elif answer == "3":
            print("Au revoir et à bientôt !")
            exit()
        else:
            print("Choix invalide. Veuillez réessayer.")

if __name__ == "__main__":
    main()