# Legacy App - Gestion Simple des Clients

Ce projet est une application legacy de gestion simple des clients. L’objectif est d’analyser le code existant, d’identifier ses points faibles et de proposer des améliorations (refactoring, modularisation, gestion améliorée des erreurs, etc.).

---

## Contenu du Projet

- **legacy_app.py** : Code source de l’application.
- **clients.txt** : Fichier de données contenant la liste des clients.

---

## Fonctionnalités de l'Application

L’application permet de :
- **Afficher les clients** : Lire le fichier `clients.txt` et afficher la liste des clients enregistrés.
- **Ajouter un client** : Demander à l’utilisateur un nom de client, l’ajouter à la liste et enregistrer la mise à jour dans `clients.txt`.
- **Supprimer un client** : Afficher la liste des clients avec leur numéro d’index, permettre à l’utilisateur de sélectionner un client à supprimer, puis mettre à jour le fichier.
- **Menu interactif** : Fournir une interface en ligne de commande pour naviguer entre ces fonctionnalités.

---

## Consignes pour l'Atelier

1. **Analyse du code :**
   - **Diagnostic initial** : Identifiez les points faibles du code.
   - **Relever la dette technique** : Notez les pratiques qui ne respectent pas les standards actuels.

2. **Utilisation de l'Application :**
   - Exécutez l’application via la commande :
     ```bash
     python legacy_app.py
     ```
   - Parcourez les différentes options du menu pour tester les fonctionnalités.

3. **Objectifs Pédagogiques :**
   - **Compréhension** : Comprendre le fonctionnement d’une application legacy et ses limitations.
   - **Diagnostic** : Identifier des opportunités d’amélioration (par exemple, utilisation des context managers, modularisation, amélioration de la gestion des erreurs).
   - **Proposition de Refactoring** : Préparer des propositions pour moderniser et rendre le code plus maintenable (ajout de tests automatisés, séparation des responsabilités, etc.).

4. **Travail en Groupe :**
   - Discutez en sous-groupes pour comparer vos observations.
   - Préparez une présentation synthétique des problèmes identifiés et des axes de refactoring possibles.

5. **Documentation et Outils :**
   - Vous pouvez utiliser tout outil pouvant vous aider à identifier des problèmes (LLM inclus).
   - Notez toutes vos observations dans un document de travail qui servira de base pour le refactoring ultérieur.

---

## Bonnes Pratiques et Ressources

- **Gestion des Fichiers** : Pensez à utiliser les context managers (`with open(...) as f:`) pour éviter les problèmes de gestion manuelle de descripteurs de fichiers.
- **Modularisation** : Envisagez de séparer la logique de lecture/écriture des fichiers de la logique métier.
- **Gestion des Erreurs** : Améliorez la gestion des exceptions en différenciant les types d’erreurs et en fournissant des messages plus explicites.
- **Tests** : Introduisez des tests unitaires pour vérifier le bon fonctionnement de chaque fonctionnalité.

Pour en savoir plus sur les bonnes pratiques en maintenance applicative, vous pouvez consulter les ressources suivantes :
- [Guide sur le refactoring](https://refactoring.guru/fr)
- [Documentation Python sur la gestion des fichiers](https://docs.python.org/fr/3/tutorial/inputoutput.html)

