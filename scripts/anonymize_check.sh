#!/usr/bin/env bash
# Heuristic scan for identity leaks before creating the anonymous mirror.
# Put YOUR real identifiers in a local file `.identity_patterns` (one extended
# regex per line). That file is gitignored, so it never reaches the mirror.
# See .identity_patterns.example.
set -u
PF="${1:-.identity_patterns}"
if [[ ! -f "$PF" ]]; then
  echo "No patterns file '$PF'."
  echo "Copy .identity_patterns.example to .identity_patterns and fill it in."
  exit 2
fi
PAT="$(grep -v '^[[:space:]]*$' "$PF" | paste -sd'|' -)"
echo "Scanning working tree for: $PAT"
if grep -rInE "$PAT" . \
     --exclude-dir=.git --exclude-dir=.venv --exclude-dir=node_modules \
     --exclude=".identity_patterns" ; then
  echo ""
  echo ">> Matches found — anonymize the above BEFORE publishing the mirror."
  echo "   Also check commit author metadata: git log --format='%an %ae' | sort -u"
  exit 1
else
  echo ">> No matches for the current pattern list (only as good as your list)."
fi
