from client_manager import ClientManager  # Gestion via fichier
from client_db import ClientDB  # Gestion via SQLite

# Choisir le mode de stockage
USE_DATABASE = True  # True pour SQLite, False pour fichier

# Initialiser le bon gestionnaire
db = ClientDB() if USE_DATABASE else ClientManager()

def ajouter_client():
    """Ajoute un client"""
    nom = input("Entrez le nom du client : ")
    db.ajouter_client(nom)

def supprimer_client():
    """Supprime un client"""
    db.afficher_clients()
    try:
        client_id = int(input("Numéro du client à supprimer : ")) - (0 if USE_DATABASE else 1)
        db.supprimer_client(client_id)
    except ValueError:
        print("Entrée invalide.")

def afficher_logs():
    """Affiche le contenu du fichier logs.txt"""
    try:
        with open("logs.txt", "r") as f:
            logs = f.readlines()
            if logs:
                print("\n=== Historique des logs ===")
                for log in logs:
                    print(log.strip())
            else:
                print("Aucun log enregistré.")
    except FileNotFoundError:
        print("Aucun fichier de logs trouvé.")

def menu():
    """Menu principal"""
    while True:
        print("\n=== Menu ===")
        print("1. Afficher les clients")
        print("2. Ajouter un client")
        print("3. Supprimer un client")
        print("4. Voir l'historique des logs")
        print("5. Quitter")
        choix = input("Votre choix : ")

        if choix == "1":
            db.afficher_clients()
        elif choix == "2":
            ajouter_client()
        elif choix == "3":
            supprimer_client()
        elif choix == "4":
            afficher_logs()
        elif choix == "5":
            print("Au revoir !")
            break
        else:
            print("Choix invalide.")

if __name__ == "__main__":
    menu()
