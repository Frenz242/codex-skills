"""Mirror workflow labels to native GitHub issue fields. Preview unless --apply."""
import argparse
import json
import re
import subprocess
import sys

STATUS = {"agent:ready": "Todo", "agent:in-progress": "In progress",
          "agent:needs-review": "In review", "agent:waiting-on-merge": "In review",
          "agent:blocked": "Backlog"}
TYPE = {"type:bug": "Bug", "type:enhancement": "Feature",
        "type:maintenance": "Task", "type:documentation": "Task"}


def api(path, **fields):
    args = ["gh", "api", path]
    if fields:
        args.extend(["--method", "PATCH"])
        for key, value in fields.items():
            args.extend(["-f", f"{key}={value}"])
    result = subprocess.run(args, capture_output=True, timeout=60)
    if result.returncode:
        message = result.stderr.decode(errors="replace")
        if "rate limit" in message.lower() or "HTTP 429" in message:
            sys.exit("Rate limited. Stop and recheck remaining scope later.")
        status = re.search(r"HTTP \d{3}", message)
        raise OSError(f"gh api {path} exited {result.returncode} ({status[0] if status else 'request failed'})")
    return json.loads(result.stdout)


def open_issues(root):
    # Snapshot all pages before any write. REST issue lists include PRs.
    issues = {}
    page = 1
    while True:
        rows = api(f"{root}/issues?state=open&sort=created&direction=asc&per_page=100&page={page}")
        for row in rows:
            if "pull_request" not in row:
                issues[row["number"]] = row
        if len(rows) < 100:
            return issues
        page += 1


def name(issue, field):
    return (issue[field] or {}).get("name")


def plan(issue, available):
    labels = {label["name"].lower() for label in issue["labels"]}
    changes, gaps = {}, []
    for field, prefix, mapping in (("status", "agent:", STATUS), ("type", "type:", TYPE)):
        matches = [label for label in labels if label.startswith(prefix)]
        if field not in available:
            continue
        if field not in issue:
            gaps.append(f"{field} missing from response")
            continue
        current = name(issue, field)
        if not matches:
            if field != "status" or current:
                continue
            target = "Backlog"
        elif len(matches) == 1 and matches[0] in mapping:
            target = mapping[matches[0]]
        else:
            gaps.append(f"ambiguous or unknown {prefix} labels")
            continue
        if target == current:
            continue
        if current and current not in mapping.values():
            gaps.append(f"preserved custom {field} or draft")
        elif target not in available[field]:
            gaps.append(f"{target} unavailable")
        else:
            changes[field] = target
    return changes, gaps


def eligible(issue, root, number):
    return (issue["state"] == "open" and "pull_request" not in issue
            and issue["number"] == number
            and issue["repository_url"].lower().endswith("/" + root.lower()))


def reconcile(root, numbers, apply):
    available = {}
    failures = (subprocess.SubprocessError, OSError, ValueError, KeyError, TypeError, AttributeError)
    for field, endpoint in (("status", "planning-statuses"), ("type", "issue-types")):
        try:
            options = api(f"{root}/{endpoint}")
            available[field] = {opt["name"] for opt in options if opt.get("is_enabled", True)}
            print(field, sorted(available[field]))
        except failures as error:
            print(f"{field} discovery failed: {error}", file=sys.stderr)
    incomplete = len(available) != 2
    try:
        issues = dict.fromkeys(numbers) if numbers is not None else open_issues(root)
    except failures as error:
        print(f"Inventory incomplete: {error}", file=sys.stderr)
        return 1
    print(f"Inventory: {len(issues)}")
    changed = 0
    for number, snapshot in issues.items():
        path = f"{root}/issues/{number}"
        try:
            issue = snapshot or api(path)
            if not eligible(issue, root, number):
                print(f"#{number} skipped: closed, PR or moved")
                continue
            fields, gaps = plan(issue, available)
            if fields and apply and snapshot:
                issue = api(path)
                if not eligible(issue, root, number):
                    print(f"#{number} skipped after refresh")
                    continue
                fields, gaps = plan(issue, available)
            if gaps:
                print(f"#{number} skipped fields: {', '.join(gaps)}")
                incomplete = True
            if not fields:
                continue
            before = {field: name(issue, field) for field in fields}
            print(f"#{number} {before} -> {fields}")
            if apply:
                api(path, **fields)
                after = api(path)
                if (not eligible(after, root, number)
                        or sorted(x["name"] for x in issue["labels"]) != sorted(x["name"] for x in after["labels"])
                        or any(name(after, key) != value for key, value in fields.items())
                        or plan(after, available)[0]):
                    print(f"#{number} concurrent change or unverified write")
                    incomplete = True
                    continue
            changed += 1
        except failures as error:
            print(f"#{number} incomplete: {error}", file=sys.stderr)
            incomplete = True
    print("Verified changes:" if apply else "Proposed changes:", changed)
    return int(incomplete)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", required=True, help="verified OWNER/REPO on the active gh host")
    scope = parser.add_mutually_exclusive_group(required=True)
    scope.add_argument("--all-open", action="store_true")
    scope.add_argument("--issues", nargs="+", type=int)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    if not re.fullmatch(r"[\w.-]+/[\w.-]+", args.repo) or any(
            part in (".", "..") for part in args.repo.split("/")):
        parser.error("expected OWNER/REPO")
    sys.exit(reconcile("repos/" + args.repo, args.issues, args.apply))
