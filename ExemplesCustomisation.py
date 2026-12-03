# Pour un menu plus interactif
# Commencer par importer la librairie console-menu :
# py -m pip install console-menu
# ou
# python -m pip install console-menu

# Puis tester ce programme pour tester le rendu

from consolemenu import ConsoleMenu
from consolemenu.items import FunctionItem

import time

def fonction1():
    # Pour rendre vos programmes plus "colorés"
    tabCouleurs = ["\033[1;34mbleu\033[0m","\033[0;32mvert\033[0m",\
    "\033[0;35mrose\033[0m", "\033[0;33mjaune\033[0m",\
    "\033[0;31mrouge\033[0m","\033[0;37mblanc\033[0m"]
    print("\n\n")
    print("\nPour rendre vos programmes plus \"colorés\" :\n")
    for couleur in tabCouleurs :
        print(couleur, end=" ") # end=" " pour mettre un espace entre les variables, sans faire de saut de ligne


def fonction2():
    # Pour ajouter un temps de pause
    time.sleep(2)

    print("... Après quelques secondes\n")
    time.sleep(1)

def fonction3():
    print("\nPour ajouter un peu de \"vie\" à vos programmes :\n")
    # https://www.unicode.org/emoji/charts/full-emoji-list.html
    print(f"\U00002744") 
    print(f"\U00002603")
    print(f"\U000026C4")    
    print("")
    print(f"\U0001f45C") 	
    print("")
    print(f"\U0001f4C5")
    print(f"\U0001f5D3")
    print("")
    print(f"\U0001f9E4")
    print(f"\U0001f9E3")
    print("")
    print(f"\U0001f44D")
    print(f"\U0001f496")
    print(f"\U0001f499")
    print("")
    print(f"\U0001f600")
    print(f"\U0001f605")
    print("") 
    time.sleep(4)


menu = ConsoleMenu("Mon menu", "Choisis une option")
menu.append_item(FunctionItem("Choix 1", fonction1))
menu.append_item(FunctionItem("Choix 2", fonction2))
menu.append_item(FunctionItem("Choix 3", fonction3))
menu.show()



