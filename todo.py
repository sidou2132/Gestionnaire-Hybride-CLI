#!/usr/bin/env python3
"""
Mini Agenda / Todo-list
Gestion de tâches avec fichiers texte
"""

import os
import subprocess
from datetime import datetime

FICHIER_TACHES = "data/taches.txt"
FICHIER_ARCHIVE = "data/archive.txt"


# ─── Utilitaires fichiers ───────────────────────────────────────────────

def charger_taches():
    """Charge les tâches depuis le fichier texte dans une liste de dictionnaires."""
    taches = []
    if not os.path.exists(FICHIER_TACHES):
        return taches
    with open(FICHIER_TACHES, "r") as f:
        for ligne in f:
            ligne = ligne.strip()
            if ligne:
                parties = ligne.split("|")
                if len(parties) == 4:
                    taches.append({
                        "id":       parties[0],
                        "titre":    parties[1],
                        "priorite": parties[2],
                        "date":     parties[3]
                    })
    return taches


def sauvegarder_taches(taches):
    """Sauvegarde la liste de dictionnaires dans le fichier texte."""
    os.makedirs("data", exist_ok=True)
    with open(FICHIER_TACHES, "w") as f:
        for t in taches:
            f.write(f"{t['id']}|{t['titre']}|{t['priorite']}|{t['date']}\n")


def generer_id(taches):
    """Génère un ID unique (max existant + 1)."""
    if not taches:
        return "1"
    ids = [int(t["id"]) for t in taches if t["id"].isdigit()]
    return str(max(ids) + 1) if ids else "1"


# ─── Fonctions principales ──────────────────────────────────────────────

def ajouter_tache():
    titre = input("  Titre de la tâche : ").strip()
    if not titre:
        print("  ⚠ Titre vide, annulé.")
        return

    print("  Priorité : 1=Haute  2=Normale  3=Basse")
    choix = input("  Votre choix [2] : ").strip() or "2"
    priorites = {"1": "Haute", "2": "Normale", "3": "Basse"}
    priorite = priorites.get(choix, "Normale")

    taches = charger_taches()
    nouvelle = {
        "id":       generer_id(taches),
        "titre":    titre,
        "priorite": priorite,
        "date":     datetime.now().strftime("%Y-%m-%d %H:%M")
    }
    taches.append(nouvelle)
    sauvegarder_taches(taches)
    print(f"  ✓ Tâche #{nouvelle['id']} ajoutée.")


def lister_taches():
    taches = charger_taches()
    if not taches:
        print("  Aucune tâche pour le moment.")
        return

    couleurs = {"Haute": "\033[91m", "Normale": "\033[93m", "Basse": "\033[92m"}
    reset = "\033[0m"

    print(f"\n  {'ID':<5} {'TITRE':<30} {'PRIORITÉ':<10} {'DATE'}")
    print("  " + "-" * 60)
    for t in taches:
        coul = couleurs.get(t["priorite"], "")
        print(f"  {t['id']:<5} {t['titre']:<30} {coul}{t['priorite']:<10}{reset} {t['date']}")
    print()


def supprimer_tache():
    lister_taches()
    taches = charger_taches()
    if not taches:
        return
    tid = input("  ID de la tâche à supprimer : ").strip()
    nouvelles = [t for t in taches if t["id"] != tid]
    if len(nouvelles) == len(taches):
        print("  ⚠ ID introuvable.")
    else:
        sauvegarder_taches(nouvelles)
        print(f"  ✓ Tâche #{tid} supprimée.")


def rechercher_tache():
    """Utilise grep (bash) pour rechercher dans le fichier."""
    if not os.path.exists(FICHIER_TACHES):
        print("  Aucune tâche enregistrée.")
        return
    mot = input("  Mot-clé à rechercher : ").strip()
    print(f"\n  Résultats pour « {mot} » :\n")
    # Appel bash : grep insensible à la casse
    result = subprocess.run(
        ["grep", "-i", mot, FICHIER_TACHES],
        capture_output=True, text=True
    )
    if result.stdout:
        for ligne in result.stdout.strip().split("\n"):
            parties = ligne.split("|")
            if len(parties) == 4:
                print(f"  #{parties[0]} — {parties[1]} [{parties[2]}] le {parties[3]}")
    else:
        print("  Aucun résultat.")


def archiver_terminees():
    """Déplace les tâches sélectionnées vers l'archive via bash (sed + append)."""
    lister_taches()
    taches = charger_taches()
    if not taches:
        return
    tid = input("  ID de la tâche terminée à archiver : ").strip()
    cible = next((t for t in taches if t["id"] == tid), None)
    if not cible:
        print("  ⚠ ID introuvable.")
        return

    # Écriture dans l'archive
    os.makedirs("data", exist_ok=True)
    with open(FICHIER_ARCHIVE, "a") as f:
        f.write(f"{cible['id']}|{cible['titre']}|{cible['priorite']}|{cible['date']}|archivé le {datetime.now().strftime('%Y-%m-%d %H:%M')}\n")

    nouvelles = [t for t in taches if t["id"] != tid]
    sauvegarder_taches(nouvelles)
    print(f"  ✓ Tâche #{tid} archivée.")


def voir_archive():
    if not os.path.exists(FICHIER_ARCHIVE):
        print("  Aucune tâche archivée.")
        return
    print("\n  ── ARCHIVE ──")
    with open(FICHIER_ARCHIVE, "r") as f:
        for ligne in f:
            parties = ligne.strip().split("|")
            if len(parties) == 5:
                print(f"  #{parties[0]} — {parties[1]} [{parties[2]}] — {parties[4]}")
    print()


def statistiques():
    """Affiche des stats simples via un dictionnaire de comptage."""
    taches = charger_taches()
    if not taches:
        print("  Aucune tâche.")
        return

    stats = {"Haute": 0, "Normale": 0, "Basse": 0}
    for t in taches:
        if t["priorite"] in stats:
            stats[t["priorite"]] += 1

    print(f"\n  Total : {len(taches)} tâche(s)")
    for priorite, nb in stats.items():
        barre = "█" * nb
        print(f"  {priorite:<8} : {barre} ({nb})")
    print()


# ─── Menu principal ─────────────────────────────────────────────────────

def menu():
    options = {
        "1": ("Ajouter une tâche",       ajouter_tache),
        "2": ("Lister les tâches",        lister_taches),
        "3": ("Supprimer une tâche",      supprimer_tache),
        "4": ("Rechercher (grep)",        rechercher_tache),
        "5": ("Archiver une tâche",       archiver_terminees),
        "6": ("Voir l'archive",           voir_archive),
        "7": ("Statistiques",             statistiques),
        "0": ("Quitter",                  None),
    }

    while True:
        print("\n╔══════════════════════════════╗")
        print("║      MINI AGENDA TODO        ║")
        print("╠══════════════════════════════╣")
        for k, (label, _) in options.items():
            print(f"║  {k}. {label:<26}║")
        print("╚══════════════════════════════╝")

        choix = input("  Votre choix : ").strip()
        if choix == "0":
            print("  Au revoir !\n")
            break
        elif choix in options:
            print()
            options[choix][1]()
        else:
            print("  ⚠ Choix invalide.")


if __name__ == "__main__":
    menu()

