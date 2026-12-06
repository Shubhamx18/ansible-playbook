# Idempotency review checklist

Ansible is designed to converge managed systems to a desired state. A task is *idempotent* when repeating it without input changes does not cause further changes.

## Before execution

1. Confirm the inventory and intended host group.
2. Run `ansible-playbook -i INVENTORY PLAYBOOK --syntax-check`.
3. Run `ansible-playbook -i INVENTORY PLAYBOOK --list-hosts`.
4. Check for secrets in playbook files; use Ansible Vault where needed.
5. Prefer declarative modules such as `ansible.builtin.package`, `file`, `template`, and `service` over unconditional `shell` or `command`.

## Lab workflow (authorized test hosts only)

```bash
ansible-playbook -i INVENTORY PLAYBOOK --check --diff
ansible-playbook -i INVENTORY PLAYBOOK --diff
ansible-playbook -i INVENTORY PLAYBOOK --diff
```

Review the second real run: it should usually report `changed=0` for unchanged input. Check mode is only a prediction and may not be supported by all modules.

## Common non-idempotent patterns

- `shell: echo ... >> file` appends on every run; use `lineinfile` where appropriate.
- `command: systemctl restart nginx` restarts every run; use a handler triggered by template changes.
- An unguarded command task always reports changed; prefer modules or explicit `changed_when`.

Don't run these commands against production without separate approval.
