# Ansible operations review lab

This lab adds **read-only preflight checks** for the existing `playbooks/` directory. It does not install packages, change target hosts, or modify existing playbooks.

## Prerequisites

- Ansible installed on the control node
- An existing Ansible inventory you are authorized to inspect
- Bash

From the repository root:

```bash
bash docs/operations-review/scripts/inventory-audit.sh inventories/hosts.ini
bash docs/operations-review/scripts/playbook-preflight.sh inventories/hosts.ini playbooks/2_Install_Nginx.yml
bash docs/operations-review/tests/shell-syntax.sh
```

Replace `inventories/hosts.ini` with the path to your real inventory; the current repository has Markdown inventory examples, not a ready-to-run `hosts.ini`.

The scripts perform inventory inspection, syntax checking, and host listing **only**. They do not contact managed hosts. For check mode and deployment instructions, see `idempotency-checklist.md`.
