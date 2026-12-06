#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 1 ]]; then
  echo "Usage: bash inventory-audit.sh INVENTORY" >&2
  exit 2
fi

inventory="$1"
if [[ ! -f "$inventory" && ! -d "$inventory" ]]; then
  echo "Inventory not found: $inventory" >&2
  exit 2
fi

command -v ansible-inventory >/dev/null 2>&1 || {
  echo "ansible-inventory is not installed" >&2
  exit 127
}

echo "Inventory graph (hostnames only):"
ansible-inventory -i "$inventory" --graph
echo
echo "Review the listed hosts before any deployment."
