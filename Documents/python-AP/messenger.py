from datetime import datetime
from colorama import Fore
import json



def load_server_data_from_file():
    with open("storage.json","r") as fichier:
        server_data = json.load(fichier)
        users = [User(u["id"], u["name"]) for u in server_data["users"]]

    channels = [Channel(c["id"], c["name"], c["member_ids"])
        for c in server_data["channels"]]

    messages = [Message( m["id"], datetime.strptime(m["reception_date"], "%Y-%m-%d %H:%M:%S"), m["sender_id"],m["channel"],m["content"])
                for m in server_data["messages"] ]

    return {"users": users, "channels": channels, "messages": messages}


   
server_data= load_server_data_from_file()

def serialisation():
    with open('storage.json', 'w') as f:
        json.dump(server_data, f, indent=4)

def id_nom(id):
    for user in server_data["users"]:
        if user["id"]==id:
            return user["name"]
def nom_id(nom):
    for user in server_data["users"]:
        if user["name"]==nom:
            return user["id"]

def ecrire_message():
    id2=0
    id3=choix_Idm(id2)
    groupe = input("Nom du groupe: ")
    for channel in server_data["channels"]:
        if channel["name"]==groupe:
            id_groupe=channel["id"]
    sender = input("Ton nom d'utilisateur: ")
    id_sender = nom_id(sender)
    if id_sender is None:
        print("Utilisateur introuvable")
        return

    contenu = input("Message: ")

    nouveau_message = { "id": id3,
        "channel": id_groupe,
        "sender_id": id_sender,
        "reception_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "content": contenu,
    }
    server_data["messages"].append(nouveau_message)
    serialisation()

def Menu_principal():
    print('\n')
    print('=== Messenger ===\n')
    print('x. Leave')
    print('a. Afficher les utilisateurs')
    print('b.Afficher les groupes' )
    print('+u. Ajout d utilisateurs')
    print('+g. Ajout d un groupe')
    print('+e. Ecrire message')
    print('\n')
    choice = input('Select an option: ')

    if choice == 'x':
        print('Bye!')
    elif choice == 'a':
        for users in server_data["users"]:
            print(Fore.RED + users["name"]+ Fore.RESET+' - ' + str(users["id"]))
        Menu_principal()    
    elif choice == 'b':
        for channels in server_data["channels"]:
            print(channels["name"])
        Menu_groupe()
    elif choice == '+u':
        id2=0
        id3=choix_Idu(id2)
        name2 = input('Nom utilisateur: ')
        Nouveau_user={}
        Nouveau_user["name"]=name2
        Nouveau_user["id"]= id3
        server_data["users"].append(Nouveau_user)
        Menu_principal()
    elif choice=='+g':
        for users in server_data["users"]:
            print(users["name"]+' - ' + str(users["id"]))

        id2=0
        id3=choix_Idg(id2)
        name2 = input('Nom du groupe: ')
        longueur= int(input("Nombre de membres: "))
        Liste_id=[]
        for membre in range(longueur):
            idm=input('Id d un membre: ')
            idm2=entier(idm)
            Liste_id.append(idm2)
        Nouveau_groupe={}
        Nouveau_groupe["name"]=name2
        Nouveau_groupe["id"]= id3
        Nouveau_groupe["member_ids"] = Liste_id
        server_data["channels"].append(Nouveau_groupe)
        Menu_principal()
    elif choice=='+e':
        ecrire_message()
        #Menu_principal()





def entier(n):
    while not n.isdigit():
        print("L'id renseigné n'est pas un entier")
        n=input('Id d un membre: ')
    m=int(n)
    return m

def choix_Idu(id2):
    if any(user["id"] == id2 for user in server_data["users"]):
        id2+=1
        return choix_Idu(id2)
    return id2

def choix_Idg(id2):
    if any(channels["id"] == id2 for channels in server_data["channels"]):
        id2+=1
        return choix_Idg(id2)
    return id2

def choix_Idm(id2):
    if any(message["id"] == id2 for message in server_data["messages"]):
        id2+=1
        return choix_Idm(id2)
    return id2



def Menu_groupe():
    print('\n')
    print('=== Messenger ===\n')
    print('x. Leave')
    print('c. Afficher les messages de groupe')
    print('r. retour au menu principal')
    print('\n')
    choice = input('Select an option: ')
   

   
    if choice == 'c':
        groupe = input('Select a group name: ')
        id=0 # 0 permet juste d'affecter une valeure random
        for channels in server_data["channels"]:
            if channels["name"]== groupe:
                id=channels["id"]
        for messages in server_data["messages"]:
            if messages["channel"]==id:
                print( str(messages["reception_date"]) +'  '+ Fore.BLUE + str(id_nom(messages["sender_id"]))+Fore.RESET+'-'+ str(messages["content"]))
        Menu_groupe()

    if choice=='r':
        Menu_principal()
           
    if choice == 'x':
        print('Bye!')
    else:
        print('Unknown option:', choice)



Menu_principal()


class User:
    def __init__(self, id, name):
        self.id = id
        self.name = name

class Channel:
    def __init__(self, id, name, member_ids):
        self.id = id
        self.name = name
        self.member_ids = member_ids

class Message:
    def __init__(self, id, reception_date, sender_id, channel, content):
        self.id = id
        self.reception_date = reception_date  # un objet datetime
        self.sender_id = sender_id
        self.channel = channel
        self.content = content








        




