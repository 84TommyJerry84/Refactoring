import sqlite3
import logging

logging.basicConfig(
    filename="logs.txt",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class ClientDB:
    def __init__(self, db_path="clients.db"):
        self.db_path = db_path
        self.conn = sqlite3.connect(self.db_path)
        self._init_db()

    def _init_db(self):
        """Crée la table des clients si elle n'existe pas."""
        cur = self.conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS clients (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT NOT NULL
            )
        """)
        self.conn.commit()

    def ajouter_client(self, nom):
        """Ajoute un client en base de données."""
        cur = self.conn.cursor()
        cur.execute("INSERT INTO clients (nom) VALUES (?)", (nom,))
        self.conn.commit()
        logging.info(f"Client ajouté : {nom}")
        print(f"Client ajouté : {nom}")

    def lire_clients(self):
        """Récupère tous les clients enregistrés."""
        cur = self.conn.cursor()
        cur.execute("SELECT id, nom FROM clients")
        return cur.fetchall()

    def afficher_clients(self):
        """Affiche tous les clients."""
        clients = self.lire_clients()
        if clients:
            print("\nListe des clients enregistrés :")
            for client in clients:
                print(f"{client[0]}. {client[1]}")
        else:
            print("Aucun client enregistré.")

    def supprimer_client(self, client_id):
        """Supprime un client par son ID."""
        cur = self.conn.cursor()
        cur.execute("DELETE FROM clients WHERE id = ?", (client_id,))
        self.conn.commit()
        logging.info(f"Client supprimé avec ID : {client_id}")
        print(f"Client supprimé avec l'ID {client_id}")

    def close_connection(self):
        """Ferme proprement la connexion."""
        self.conn.close()