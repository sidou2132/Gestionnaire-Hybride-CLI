#!/bin/bash
# ─────────────────────────────────────────────
#  todo_tools.sh — Outils bash pour le todo
#  Usage : bash todo_tools.sh [commande]
# ─────────────────────────────────────────────
 
FICHIER="data/taches.txt"
ARCHIVE="data/archive.txt"
 
# Crée le dossier data si besoin
mkdir -p data
 
# ── Affiche l'aide ─────────────────────────────
aide() {
    echo ""
    echo "  Utilisation : bash todo_tools.sh [commande]"
    echo ""
    echo "  Commandes disponibles :"
    echo "    stats       Statistiques rapides"
    echo "    haute       Affiche uniquement les tâches Haute priorité"
    echo "    export      Exporte les tâches en .csv"
    echo "    purge       Vide toutes les tâches (avec confirmation)"
    echo "    count       Compte le nombre de tâches"
    echo ""
}
 
# ── Stats rapides ──────────────────────────────
stats() {
    if [ ! -f "$FICHIER" ]; then
        echo "  Aucune tâche trouvée."
        exit 0
    fi
 
    total=$(wc -l < "$FICHIER")
    haute=$(grep -c "Haute" "$FICHIER" 2>/dev/null || echo 0)
    normale=$(grep -c "Normale" "$FICHIER" 2>/dev/null || echo 0)
    basse=$(grep -c "Basse" "$FICHIER" 2>/dev/null || echo 0)
 
    echo ""
    echo "  ── Statistiques ──────────────────"
    echo "  Total tâches : $total"
    echo "  Haute        : $haute"
    echo "  Normale      : $normale"
    echo "  Basse        : $basse"
    echo ""
}
 
# ── Tâches haute priorité ──────────────────────
haute_priorite() {
    echo ""
    echo "  ── Tâches HAUTE priorité ─────────"
    if [ ! -f "$FICHIER" ]; then
        echo "  Aucune tâche."
        exit 0
    fi
 
    # On filtre avec grep, on reformate avec sed
    grep "Haute" "$FICHIER" | sed 's/|/ — /g' | while read -r ligne; do
        echo "  • $ligne"
    done
    echo ""
}
 
# ── Export CSV ─────────────────────────────────
export_csv() {
    sortie="data/export_$(date +%Y%m%d_%H%M%S).csv"
    echo "id,titre,priorite,date" > "$sortie"
 
    if [ -f "$FICHIER" ]; then
        # sed remplace les | par des virgules
        sed 's/|/,/g' "$FICHIER" >> "$sortie"
    fi
 
    echo "  ✓ Export généré : $sortie"
}
 
# ── Purge ──────────────────────────────────────
purge() {
    echo -n "  ⚠ Supprimer TOUTES les tâches ? [o/N] : "
    read reponse
    if [ "$reponse" = "o" ] || [ "$reponse" = "O" ]; then
        > "$FICHIER"
        echo "  ✓ Toutes les tâches supprimées."
    else
        echo "  Annulé."
    fi
}
 
# ── Compter ────────────────────────────────────
compter() {
    if [ ! -f "$FICHIER" ]; then
        echo "  0 tâche."
    else
        nb=$(wc -l < "$FICHIER")
        echo "  $nb tâche(s) en cours."
    fi
}
 
# ── Routeur de commandes ───────────────────────
case "$1" in
    stats)         stats ;;
    haute)         haute_priorite ;;
    export)        export_csv ;;
    purge)         purge ;;
    count)         compter ;;
    *)             aide ;;
esac