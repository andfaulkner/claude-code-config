#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(dirname "$0")"

usage() {
  cat <<'EOF'
Usage: ./run.sh <command> [options]

Commands:
  add       Append new spinner verbs from config (skip duplicates)
  replace   Replace all spinner verbs with the ones from config

Options:
  -f, --file <path>   Use a custom verbs file instead of config/spinnerVerbs.txt
  -h, --help          Show this help menu
EOF
}

if [[ $# -eq 0 ]] || [[ "$1" == "-h" ]] || [[ "$1" == "--help" ]]; then
  usage
  exit 0
fi

command="$1"
shift

case "$command" in
  add)
    exec python3 "$SCRIPT_DIR/scripts/add-spinner-verbs.py" "$@"
    ;;
  replace)
    exec python3 "$SCRIPT_DIR/scripts/add-spinner-verbs.py" --replace "$@"
    ;;
  *)
    echo "Unknown command: $command" >&2
    echo >&2
    usage >&2
    exit 1
    ;;
esac
