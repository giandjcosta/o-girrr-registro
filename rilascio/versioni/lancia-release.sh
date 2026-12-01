#!/usr/bin/env bash
# Crea la release su GitHub di una versione appena pubblicata sul sito (Claude, 1° dicembre 2026, richiesta di Gianluca).
# Uso, dopo aver pubblicato versioni.json su gh-pages:  bash rilascio/versioni/lancia-release.sh 6.9.3
# Lancia il workflow «Claude - Release automatiche» del sito (che crea il tag vX.Y.Z sul commit di gh-pages e la release con messaggio e
# changelog di versioni.json) e aspetta che la release compaia. Serve la CLI «gh». Il cron del workflow (ogni 3 ore) resta come rete di sicurezza.
set -eu
V="${1:?Indica la versione, per esempio 6.9.3}"
R=giandjcosta/o-fant-a-girrr
gh api -X POST "repos/$R/actions/workflows/release-automatiche.yml/dispatches" -f ref=main -f "inputs[versione]=$V"
echo "Lanciato il workflow delle release per la $V."
for i in $(seq 1 12); do
  sleep 15
  if gh api "repos/$R/releases/tags/v$V" --jq '.html_url' 2>/dev/null; then echo "Release creata."; exit 0; fi
done
echo "La release v$V non è ancora comparsa: guarda Actions › Claude - Release automatiche." >&2
exit 1
