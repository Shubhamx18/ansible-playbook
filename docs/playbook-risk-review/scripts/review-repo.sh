#!/usr/bin/env bash
set -euo pipefail
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
python3 "$root/docs/playbook-risk-review/scripts/audit_playbooks.py" \
  "$root/playbooks/1_server_setup.yml" \
  "$root/playbooks/2_Install_Nginx.yml" \
  "$root/playbooks/3_Install_docker.yml" \
  "$root/playbooks/4_deploy_image_using_docker.yml" \
  "$root/playbooks/Setup_Kind_Cluster.yml"
