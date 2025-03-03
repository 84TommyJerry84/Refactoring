import unittest
import os
from client_manager import ClientManager
from client_db import ClientDB

class TestClientManager(unittest.TestCase):
    def setUp(self):
        """Initialisation avant chaque test : fichier temporaire."""
        self.temp_file = "test_clients.txt"
        self.manager = ClientManager(self.temp_file)

    def tearDown(self):
        """Suppression du fichier après chaque test."""
        if os.path.exists(self.temp_file):
            os.remove(self.temp_file)

    def test_ajouter_client(self):
        """Test de l'ajout d'un client dans un fichier texte."""
        self.manager.ajouter_client("Alice")
        self.assertIn("Alice", self.manager.lire_clients())

    def test_supprimer_client(self):
        """Test de la suppression d'un client."""
        self.manager.ajouter_client("Bob")
        self.manager.supprimer_client(0)
        self.assertNotIn("Bob", self.manager.lire_clients())

    def test_afficher_clients(self):
        """Test de l'affichage des clients (pas d'erreur d'exécution)."""
        self.manager.ajouter_client("Charlie")
        self.manager.afficher_clients()

class TestClientDB(unittest.TestCase):
    def setUp(self):
        """Initialisation avant chaque test : base de données temporaire."""
        self.temp_db = "test_clients.db"
        self.db = ClientDB(self.temp_db)

    def tearDown(self):
        """Ferme la connexion et supprime la base après chaque test."""
        self.db.close_connection()  # Fermer proprement la connexion
        if os.path.exists(self.temp_db):
            os.remove(self.temp_db)

    def test_ajouter_client(self):
        """Test de l'ajout d'un client dans la base SQLite."""
        self.db.ajouter_client("David")
        clients = [client[1] for client in self.db.lire_clients()]
        self.assertIn("David", clients)

    def test_supprimer_client(self):
        """Test de la suppression d'un client en base."""
        self.db.ajouter_client("Eve")
        client_id = self.db.lire_clients()[0][0]  # Récupérer l'ID
        self.db.supprimer_client(client_id)
        clients = [client[1] for client in self.db.lire_clients()]
        self.assertNotIn("Eve", clients)

    def test_afficher_clients(self):
        """Test de l'affichage des clients en base (pas d'erreur d'exécution)."""
        self.db.ajouter_client("Frank")
        self.db.afficher_clients()

if __name__ == '__main__':
    unittest.main()