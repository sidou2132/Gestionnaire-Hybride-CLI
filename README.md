# 📅 Mon Agenda Hybride (Python & Bash)
Salut ! 👋 Ce projet est le résultat d'un mois et demi de travail acharné (février - mars 2026) pour créer un outil de gestion de tâches qui ne se contente pas du minimum.

L'idée était simple : créer un agenda qui tourne parfaitement sur WSL (Linux) et qui fait communiquer plusieurs technologies entre elles.

## 🚀 Pourquoi ce projet ?
Ce n'est pas juste un "exercice d'école". J'ai passé du temps à maîtriser chaque brique du système pour comprendre comment les outils pros fonctionnent vraiment :

Python pour l'interface : C'est le cœur du programme pour gérer les tâches au quotidien.

Bash pour la puissance : J'ai codé des scripts pour analyser mes données, faire des stats et des exports en un clin d'œil.

WSL & Linux : J'ai passé des heures à configurer mon environnement pour que tout soit fluide entre Windows et Ubuntu.

## 🛠️ Ce que j'ai appris (La partie technique)
Pendant ces 6 semaines, je ne me suis pas contenté de copier du code. J'ai pris le temps de dompter :

Les bibliothèques système : Notamment subprocess en Python pour piloter le terminal comme un chef.

La gestion Linux : Permissions (chmod), formats de fichiers (le fameux duel LF vs CRLF) et les commandes de recherche comme grep.

L'organisation : Séparer proprement le code des données (dossier data/) pour avoir un projet pro.

## ⚙️ Installation & Lancement
Si tu veux tester, c'est super simple sur WSL :

Donne les droits au script : chmod +x run.sh.

Lance l'agenda : python3 todo.py.

Pour les stats ou l'export : ./run.sh stats ou ./run.sh export.
