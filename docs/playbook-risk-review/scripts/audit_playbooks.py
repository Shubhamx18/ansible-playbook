#!/usr/bin/env python3
"""Offline task risk audit. Never execute playbooks or print task arguments."""

import argparse
from pathlib import Path
import sys

try:
    import yaml
except ImportError:
    sys.exit("PyYAML is required; see requirements.txt")


def is_true(value):
    return value is True or (isinstance(value, str) and value.lower() in ("yes", "true", "on"))


def task_findings(task):
    if not isinstance(task, dict):
        return []
    issues = []
    for key in ("shell", "command", "ansible.builtin.shell", "ansible.builtin.command"):
        if key not in task:
            continue
        args = task.get("args") or {}
        action = task.get(key)
        if not isinstance(args, dict):
            args = {}
        if isinstance(action, dict):
            args = {**action, **args}
        guarded = any(k in args for k in ("creates", "removes")) or "changed_when" in task
        if not guarded:
            issues.append("R001")
        break
    if is_true(task.get("ignore_errors")):
        issues.append("R002")
    return issues


def find_tasks(play):
    if not isinstance(play, dict):
        return
    for section in ("pre_tasks", "tasks", "post_tasks", "handlers"):
        for task in play.get(section) or []:
            if not isinstance(task, dict):
                continue
            yield task
            for block_name in ("block", "rescue", "always"):
                for nested in task.get(block_name) or []:
                    if isinstance(nested, dict):
                        yield nested


def audit(path):
    with Path(path).open(encoding="utf-8") as handle:
        documents = list(yaml.safe_load_all(handle))
    report = []
    for doc in documents:
        plays = doc if isinstance(doc, list) else [doc]
        for play in plays:
            for task in find_tasks(play):
                label = str(task.get("name") or "(unnamed task)")
                for code in task_findings(task):
                    report.append((label, code))
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("playbooks", nargs="+", help="YAML playbook files to inspect")
    args = parser.parse_args()
    warnings = 0
    errors = 0
    for path in args.playbooks:
        try:
            findings = audit(path)
        except (OSError, yaml.YAMLError, ValueError, TypeError) as exc:
            errors += 1
            print(f"ERROR {path}: unable to parse ({type(exc).__name__})", file=sys.stderr)
            continue
        print(f"{path}: {len(findings)} finding(s)")
        for task, code in findings:
            print(f"  {code}: task={task}")
        warnings += len(findings)
    print(f"Completed: {warnings} finding(s), {errors} unreadable file(s)")
    return 2 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
