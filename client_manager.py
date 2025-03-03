import logging

logging.basicConfig(
    filename="logs.txt", 
    level=logging.INFO, 
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class ClientManager:
    def __init__(self, fichier="clients.txt"):
        self.fichier = fichier

    def lire_clients(self):
        """Lit les clients depuis un fichier"""
        try:
            with open(self.fichier, "r") as f:
                return f.read().splitlines()
        except FileNotFoundError:
            logging.warning("Fichier clients.txt introuvable. Création d'une nouvelle liste.")
            return []
        except Exception as e:
            logging.error(f"Erreur de lecture : {e}")
            return []

    def ecrire_clients(self, clients):
        """Écrit la liste des clients dans un fichier"""
        try:
            with open(self.fichier, "w") as f:
                f.write("\n".join(clients) + "\n")
        except Exception as e:
            logging.error(f"Erreur d'écriture : {e}")

    def ajouter_client(self, nom):
        """Ajoute un client au fichier"""
        clients = self.lire_clients()
        clients.append(nom)
        self.ecrire_clients(clients)
        logging.info(f"Client ajouté : {nom}")
        print(f"Client ajouté : {nom}")

    def afficher_clients(self):
        """Affiche les clients enregistrés"""
        clients = self.lire_clients()
        if clients:
            print("\nListe des clients enregistrés :")
            for i, client in enumerate(clients, 1):
                print(f"{i}. {client}")
        else:
            print("Aucun client enregistré.")

    def supprimer_client(self, index):
        """Supprime un client par son index"""
        clients = self.lire_clients()
        if 0 <= index < len(clients):
            client_supprime = clients.pop(index)
            self.ecrire_clients(clients)
            logging.info(f"Client supprimé : {client_supprime}")
            print(f"Client supprimé : {client_supprime}")
        else:
            logging.warning("Tentative de suppression avec un index invalide.")
            print("Index invalide.")
