# Troubleshooting common Ansible failures

| Symptom | Investigate | Safe inspection |
| --- | --- | --- |
| `UNREACHABLE` | Hostname, SSH, firewall, user, key | `ansible-inventory -i INVENTORY --graph` |
| `Permission denied` | Key permissions, user, sudo permissions | `ansible-inventory -i INVENTORY --host HOST` (redact variables) |
| `No hosts matched` | Inventory group name, `hosts:` expression | `ansible-playbook -i INVENTORY PLAYBOOK --list-hosts` |
| YAML syntax error | Indentation, module arguments | `ansible-playbook -i INVENTORY PLAYBOOK --syntax-check` |
| Repeated `changed` | Shell commands or templates with unstable values | Compare consecutive test runs |
| Handler never runs | Task did not report changed, `notify` mismatch | Review handler names and task results |

## Diagnostic order

1. Verify the inventory points to the intended environment.
2. Confirm the host group appears in `--list-hosts`.
3. Run `--syntax-check`.
4. Inspect a **redacted** dry-run or verbose log on a safe test host.
5. Fix the smallest issue and repeat validation.

Avoid exposing SSH keys, passwords, or full secret-bearing host variables in public logs.
