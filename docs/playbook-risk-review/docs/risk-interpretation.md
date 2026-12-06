# How to interpret playbook audit findings

## R001 — command-like task may not be idempotent

`command` and `shell` can be necessary, but may report a change on every execution or repeat side effects. Inspect whether the task uses `creates`/`removes`, an explicit `changed_when` condition, or a declarative module alternative. Never add `changed_when: false` merely to hide real changes.

Existing examples to inspect:

- `playbooks/3_Install_docker.yml`: shell commands for installing a GPG key and repository, and a `docker --version` check
- `playbooks/4_deploy_image_using_docker.yml`: pull/stop/remove/run sequence using command tasks
- `playbooks/Setup_Kind_Cluster.yml`: creation and inspection through shell

These are **review candidates**, not verified runtime failures.

## R002 — errors suppressed

`ignore_errors: yes` may be appropriate for an expected absence, but may also hide problems. Prefer purpose-specific modules or explicit acceptable failure handling after validating behavior.

## Safe review steps

1. Run offline audit against the existing playbooks.
2. Verify intended host groups and tasks before any lab execution.
3. On test-only infrastructure, run `--check` where supported and verify the real second run.
4. Document observed results without altering production systems.

The audit does not inspect roles, imported tasks, Jinja expansion, variable values, execution order, collection plugins, or custom module effects. A zero-warning report is not a guarantee.
