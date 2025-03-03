# legacy_app.py
# Application de gestion simple des clients (exemple legacy)


def lire_clients():
    """
    Lit les clients enregistrés dans le fichier 'clients.txt'.
    Retourne une liste de noms de clients.
    """
    try:
        # Ouverture du fichier en mode lecture (sans gestion contextuelle)
        f = open("clients.txt", "r")
        data = f.read()
        f.close()
        # Transformation de la chaîne en liste en se basant sur le retour à la ligne
        clients = data.split("\n")
        # Filtrage des entrées vides
        return [client for client in clients if client != ""]
    except Exception as e:
        print("Erreur lors de la lecture des clients : " + str(e))
        return []


def ecrire_clients(clients):
    """
    Écrit la liste des clients dans le fichier 'clients.txt'.
    Chaque client est écrit sur une nouvelle ligne.
    """
    try:
        # Ouverture du fichier en mode écriture (écrase le contenu existant)
        f = open("clients.txt", "w")
        for client in clients:
            f.write(client + "\n")
        f.close()
    except Exception as e:
        print("Erreur lors de l'écriture des clients : " + str(e))


def afficher_clients():
    """
    Affiche la liste des clients à partir du fichier.
    """
    clients = lire_clients()
    if clients:
        print("Liste des clients enregistrés :")
        for client in clients:
            print(" - " + client)
    else:
        print("Aucun client enregistré.")


def ajouter_client():
    """
    Ajoute un nouveau client à la liste.
    """
    nom = input("Entrez le nom du client : ")
    # Lecture de la liste existante puis ajout du nouveau client
    clients = lire_clients()
    clients.append(nom)
    ecrire_clients(clients)
    print("Client ajouté.")


def supprimer_client():
    """
    Supprime un client sélectionné par son index dans la liste.
    """
    clients = lire_clients()
    if not clients:
        print("Aucun client à supprimer.")
        return

    print("Liste des clients :")
    for i, client in enumerate(clients):
        print(f"{i + 1}. {client}")

    try:
        choix = int(input("Entrez le numéro du client à supprimer : "))
        if 1 <= choix <= len(clients):
            client_supprime = clients.pop(choix - 1)
            ecrire_clients(clients)
            print("Client supprimé : " + client_supprime)
        else:
            print("Choix invalide.")
    except Exception as e:
        print("Erreur : " + str(e))


def menu():
    """
    Fonction principale affichant le menu et redirigeant vers les fonctionnalités.
    """
    while True:
        print("\n=== Menu de Gestion des Clients ===")
        print("1. Afficher les clients")
        print("2. Ajouter un client")
        print("3. Supprimer un client")
        print("4. Quitter")
        choix = input("Votre choix : ")

        if choix == "1":
            afficher_clients()
        elif choix == "2":
            ajouter_client()
        elif choix == "3":
            supprimer_client()
        elif choix == "4":
            print("Au revoir !")
            break
        else:
            print("Choix invalide. Veuillez réessayer.")


if __name__ == "__main__":
    menu()
