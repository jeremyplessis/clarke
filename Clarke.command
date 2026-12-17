#!/bin/bash

# Clarke - script de lancement pour macOS (poste de Cécile, environnement dev)
# Double-cliquez sur ce fichier depuis le Finder pour lancer Clarke : le
# navigateur s'ouvre tout seul sur http://127.0.0.1:8420.
#
# Repris du lanceur de l'outil KPI :
#  - uv (https://docs.astral.sh/uv/) est installé automatiquement s'il manque ;
#  - le code est mis à jour (git pull) si le dépôt distant a bougé —
#    désactivable avec CLARKE_SANS_MISE_A_JOUR=1 ;
#  - l'environnement Python (.venv) est créé ou réparé par « uv sync ».
# Les données (base + sauvegardes) sont dans le sous-dossier « donnees ».

cd "$(dirname "$0")" || exit 1

export CLARKE_ENV="${CLARKE_ENV:-dev}"
export CLARKE_PORT="${CLARKE_PORT:-8420}"
ADRESSE="http://127.0.0.1:$CLARKE_PORT"

pause_et_quitter() {
    echo ""
    echo "Appuyez sur Entrée pour fermer cette fenêtre..."
    read
    exit "${1:-0}"
}

# --- Localiser uv : PATH, ~/.local/bin, ~/.cargo/bin ---
uv_chemin() {
    if command -v uv >/dev/null 2>&1; then
        command -v uv
    elif [ -x "$HOME/.local/bin/uv" ]; then
        echo "$HOME/.local/bin/uv"
    elif [ -x "$HOME/.cargo/bin/uv" ]; then
        echo "$HOME/.cargo/bin/uv"
    fi
}

UV="$(uv_chemin)"
if [ -z "$UV" ]; then
    echo "uv est requis : installation automatique..."
    if curl -LsSf https://astral.sh/uv/install.sh | sh; then
        export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"
        UV="$(uv_chemin)"
    fi
fi
if [ -z "$UV" ]; then
    echo "Installation de uv impossible (connexion ?). Relancez Clarke.command une fois connecté."
    pause_et_quitter 1
fi

# --- Mise à jour automatique du code ---
if [ -z "$CLARKE_SANS_MISE_A_JOUR" ] && [ -d .git ]; then
    if git -c http.lowSpeedLimit=1000 -c http.lowSpeedTime=30 fetch --quiet origin 2>/dev/null; then
        BRANCHE=$(git rev-parse --abbrev-ref HEAD 2>/dev/null)
        AMONT=$(git rev-parse --abbrev-ref --symbolic-full-name '@{upstream}' 2>/dev/null)
        [ -z "$AMONT" ] && AMONT="origin/$BRANCHE"
        RETARD=$(git rev-list --count "HEAD..$AMONT" 2>/dev/null)
        if [ -n "$RETARD" ] && [ "$RETARD" -gt 0 ] 2>/dev/null; then
            echo "Mise à jour de Clarke..."
            if git pull --ff-only --quiet origin "$BRANCHE"; then
                if [ -z "$_CLARKE_MAJ_REEXEC" ]; then
                    _CLARKE_MAJ_REEXEC=1 exec bash "$0"
                fi
            else
                echo "Attention : mise à jour impossible, lancement avec la version actuelle"
            fi
        fi
    else
        echo "Attention : GitHub injoignable, lancement avec la version actuelle"
    fi
fi

# --- Environnement Python ---
if ! "$UV" sync --frozen --quiet; then
    echo "Attention : préparation de l'environnement impossible (connexion ?)"
fi
if [ ! -x .venv/bin/python ]; then
    echo "Erreur : l'environnement n'a pas pu être préparé."
    pause_et_quitter 1
fi

# --- Déjà lancé ? On ouvre simplement le navigateur ---
if curl -fs "$ADRESSE/health" >/dev/null 2>&1; then
    echo "Clarke tourne déjà : ouverture du navigateur."
    open "$ADRESSE"
    exit 0
fi

# --- Ouvrir le navigateur dès que Clarke répond ---
(
    for _ in $(seq 1 60); do
        if curl -fs "$ADRESSE/health" >/dev/null 2>&1; then
            open "$ADRESSE"
            exit 0
        fi
        sleep 0.5
    done
) &

echo "Clarke démarre sur $ADRESSE"
echo "Pour arrêter Clarke : fermez cette fenêtre (ou Ctrl+C)."
echo ""
.venv/bin/python -m app.main
pause_et_quitter 0
