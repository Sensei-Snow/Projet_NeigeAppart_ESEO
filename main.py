'''
file:               main.py
author:             Arthur RETAILLAUD
creation_date:      03/12/2026
update_date:        19/12/2026
description:        Fichier principal du projet NeigeAppart
'''

from account import *

def main():
    print("\n********************************************************************")
    print("Bienvenue sur notre site de locations d'appartements à la montagne !\n")
    while True:
        answer = input("Première visite ou connexion à votre compte ?\n1 - Création de compte\n2 - Connexion\n3 - Quitter l'application\n")

        if answer == "1":
            print("Création d'un compte locataire")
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
            print(f"Bienvenue {first_name} {name} !")
            break

        elif answer == "2":
            print("Connexion à votre compte locataire")
            for i in range(3):
                login = input("Saisissez votre identifiant : ")
                password = input("Saisissez votre mot de passe : ")
                if rechercherCompte(login, password):
                    with open("data/accounts.json", "r") as json_file:
                        data = json.load(json_file)
                    print(f"Bienvenue {data[login]['first_name']} {data[login]['name']} !")
                    break
                else:
                    print(f"Identifiant ou mot de passe incorrect. Il reste {2 - i} tentative(s).")
            else:
                print("Tentatives de connexion échouées. Veuillez réessayer plus tard.")
            pass

        elif answer == "3":
            print("Au revoir et à bientôt !")
            exit()

        else:
            print("Choix invalide. Veuillez réessayer.")

if __name__ == "__main__":
    main()