# Ansible Playbook Validation

Replace INVENTORY and PLAYBOOK with the required file paths.

## Inventory Verification

ansible-inventory -i INVENTORY --graph

## Connectivity Check

ansible all -i INVENTORY -m ping

## Syntax Validation

ansible-playbook -i INVENTORY PLAYBOOK --syntax-check

## Dry Run

ansible-playbook -i INVENTORY PLAYBOOK --check

## Target Verification

ansible-playbook -i INVENTORY PLAYBOOK --list-hosts

## Best Practices

- Use Ansible Vault for sensitive variables.
- Prefer idempotent Ansible modules.
- Test changes in development before production.
- Use handlers for service restarts.
- Review target hosts before execution.
- Remember that check mode is not a complete simulation.
