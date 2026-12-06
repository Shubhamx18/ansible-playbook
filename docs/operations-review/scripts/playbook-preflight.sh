#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 2 ]]; then
  echo "Usage: bash playbook-preflight.sh INVENTORY PLAYBOOK" >&2
  exit 2
fi

inventory="$1"
playbook="$2"

if [[ ! -f "$inventory" && ! -d "$inventory" ]]; then
  echo "Inventory not found: $inventory" >&2
  exit 2
fi
if [[ ! -f "$playbook" ]]; then
  echo "Playbook not found: $playbook" >&2
  exit 2
fi

command -v ansible-playbook >/dev/null 2>&1 || {
  echo "ansible-playbook is not installed" >&2
  exit 127
}

echo "Step 1: Validate playbook syntax"
ansible-playbook -i "$inventory" "$playbook" --syntax-check

echo "Step 2: List targeted hosts (no SSH connections)"
ansible-playbook -i "$inventory" "$playbook" --list-hosts

echo "Preflight complete. No playbook has been executed."
