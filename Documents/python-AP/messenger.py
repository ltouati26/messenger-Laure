from datetime import datetime
from typing import Optional
from colorama import Fore
import json
from user import User
from channel import Channel
from message import Message

def load_server_data_from_file() -> dict:
    with open("storage.json", "r") as fichier:
        data = json.load(fichier)
    return {
        "users": [User.from_dict(u) for u in data["users"]],
        "channels": [Channel.from_dict(c) for c in data["channels"]],
        "messages": [Message.from_dict(m) for m in data["messages"]],
    }


server_data = load_server_data_from_file()


def save_data_to_file() -> None:
    data = {
        "users": [u.to_dict() for u in server_data["users"]],
        "channels": server_data["channels"],
        "messages": server_data["messages"],
    }
    with open("storage.json", "w") as f:
        json.dump(data, f, indent=4)


def id_nom(id: int) -> Optional[str]:
    for user in server_data["users"]:
        if user.id == id:
            return user.name
    return None


def nom_id(nom: str) -> Optional[int]:
    for user in server_data["users"]:
        if user.name == nom:
            return user.id
    return None


def ecrire_message() -> None:
    id3 = choix_Idm(0)
    groupe = input("Nom du groupe: ")
    id_groupe = None
    for channel in server_data["channels"]:
        if channel["name"] == groupe:
            id_groupe = channel["id"]
    if id_groupe is None:
        print("Groupe introuvable")
        return

    sender = input("Ton nom d'utilisateur: ")
    id_sender = nom_id(sender)
    if id_sender is None:
        print("Utilisateur introuvable")
        return

    contenu = input("Message: ")
    nouveau_message = {
        "id": id3,
        "channel": id_groupe,
        "sender_id": id_sender,
        "reception_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "content": contenu,
    }
    server_data["messages"].append(nouveau_message)
    save_data_to_file()


def Menu_principal() -> None:
    print('\n')
    print('=== Messenger ===\n')
    print('x. Leave')
    print('a. Afficher les utilisateurs')
    print('b. Afficher les groupes')
    print('+u. Ajout d utilisateurs')
    print('+g. Ajout d un groupe')
    print('+e. Ecrire message')
    print('\n')
    choice = input('Select an option: ')

    if choice == 'x':
        print('Bye!')
    elif choice == 'a':
        for user in server_data["users"]:
            print(Fore.RED + user.name + Fore.RESET + ' - ' + str(user.id))
        Menu_principal()
    elif choice == 'b':
        for channel in server_data["channels"]:
            print(channel["name"])
        Menu_groupe()
    elif choice == '+u':
        id3 = choix_Idu(0)
        name2 = input('Nom utilisateur: ')
        server_data["users"].append(User(id3, name2))
        save_data_to_file()
        Menu_principal()
    elif choice == '+g':
        for user in server_data["users"]:
            print(user.name + ' - ' + str(user.id))

        id3 = choix_Idg(0)
        name2 = input('Nom du groupe: ')
        longueur = int(input("Nombre de membres: "))
        Liste_id = []
        for _ in range(longueur):
            idm = input('Id d un membre: ')
            Liste_id.append(entier(idm))
        Nouveau_groupe = {"name": name2, "id": id3, "member_ids": Liste_id}
        server_data["channels"].append(Nouveau_groupe)
        save_data_to_file()
        Menu_principal()
    elif choice == '+e':
        ecrire_message()
        Menu_principal()
    else:
        print('Unknown option:', choice)
        Menu_principal()


def entier(n: str) -> int:
    while not n.isdigit():
        print("L'id renseigné n'est pas un entier")
        n = input('Id d un membre: ')
    return int(n)


def choix_Idu(id2: int) -> int:
    if any(user.id == id2 for user in server_data["users"]):
        return choix_Idu(id2 + 1)
    return id2


def choix_Idg(id2: int) -> int:
    if any(channel["id"] == id2 for channel in server_data["channels"]):
        return choix_Idg(id2 + 1)
    return id2


def choix_Idm(id2: int) -> int:
    if any(message["id"] == id2 for message in server_data["messages"]):
        return choix_Idm(id2 + 1)
    return id2


def Menu_groupe() -> None:
    print('\n')
    print('=== Messenger ===\n')
    print('x. Leave')
    print('c. Afficher les messages de groupe')
    print('r. retour au menu principal')
    print('\n')
    choice = input('Select an option: ')

    if choice == 'c':
        groupe = input('Select a group name: ')
        id_groupe = None
        for channel in server_data["channels"]:
            if channel["name"] == groupe:
                id_groupe = channel["id"]
        for message in server_data["messages"]:
            if message["channel"] == id_groupe:
                print(str(message["reception_date"]) + '  ' + Fore.BLUE
                      + str(id_nom(message["sender_id"])) + Fore.RESET
                      + '-' + str(message["content"]))
        Menu_groupe()
    elif choice == 'r':
        Menu_principal()
    elif choice == 'x':
        print('Bye!')
    else:
        print('Unknown option:', choice)
        Menu_groupe()


Menu_principal()

















        




