"""Classify a fetched PR head and integration tip without changing refs or index."""
import re
import subprocess
import sys


def git(*args, allowed=(0,)):
    result = subprocess.run(["git", "--no-replace-objects", *args], stdout=subprocess.PIPE)
    if result.returncode not in allowed:
        sys.exit(f"git {' '.join(args)} exited {result.returncode}, history unverified")
    return result


def classify(head, base):
    for oid in (head, base):
        if not re.fullmatch(r"[0-9a-f]{40}(?:[0-9a-f]{24})?", oid):
            sys.exit("Expected a full lowercase commit ID")
        if git("rev-parse", "--verify", oid + "^{commit}").stdout.strip() != oid.encode():
            sys.exit("Expected an exact commit ID")
    if git("rev-parse", "--is-shallow-repository").stdout.strip() != b"false":
        sys.exit("Fetch full history before classifying ancestry")
    if git("merge-base", "--is-ancestor", base, head, allowed=(0, 1)).returncode == 0:
        return "current"
    if git("merge-base", "--is-ancestor", head, base, allowed=(0, 1)).returncode == 0:
        return "fast-forward"

    # Only merge-tree exit 1 proves a conflict. Preserve the tree and stage IDs
    # for replay, including conflicts without a path in the unmerged index.
    probe = git("merge-tree", "--write-tree", head, base, allowed=(0, 1))
    if probe.returncode == 1:
        sys.stderr.buffer.write(probe.stdout)
        return "conflict"
    return "diverged"


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Usage: pr_history.py HEAD_SHA BASE_SHA")
    print(classify(*sys.argv[1:]))
