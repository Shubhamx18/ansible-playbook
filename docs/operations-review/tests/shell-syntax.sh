#!/usr/bin/env bash
set -euo pipefail
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
bash -n "$root/scripts/inventory-audit.sh"
bash -n "$root/scripts/playbook-preflight.sh"
bash -n "$root/tests/shell-syntax.sh"
echo "Three Bash syntax checks passed."
