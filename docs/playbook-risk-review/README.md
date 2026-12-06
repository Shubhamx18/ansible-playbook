# Ansible playbook risk review (offline)

A static, non-executing review of potentially non-idempotent tasks in the existing `playbooks/` directory. This complements `docs/operations-review`, which focuses on inventory and syntax preflight.

## Run from the repository root

```bash
python3 -m pip install -r docs/playbook-risk-review/requirements.txt
bash docs/playbook-risk-review/scripts/review-repo.sh
python3 -m unittest discover -s docs/playbook-risk-review/tests -v
```

To review a single YAML playbook:

```bash
python3 docs/playbook-risk-review/scripts/audit_playbooks.py playbooks/3_Install_docker.yml
```

The audit **does not** run playbooks or connect to target machines. It flags tasks for manual investigation rather than claiming they are broken. The script intentionally reports task name, source file, and rule ID, not task arguments or secrets.

## What it flags

- `R001`: `shell` or `command` without clear guard/changed-status control (`creates`, `removes`, or `changed_when`)
- `R002`: `ignore_errors: true` or `yes`; errors may be hidden

Review the flags with `docs/risk-interpretation.md`. A flagged task is not automatically wrong, and a clean result is not proof of idempotency. A real second-run test must be carried out on authorized lab hosts.
