"""Read-only comparison of an installed icm-architect folder with GitHub HEAD."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys

REPO = "RinDig/icm-architect"
NAME = "icm-architect"


def api(endpoint):
    result = subprocess.run(
        ["gh", "api", "--hostname", "github.com", f"repos/{REPO}/{endpoint}"], capture_output=True,
        check=True, timeout=30, encoding="utf-8",
    )
    return json.loads(result.stdout)


def upstream():
    revision = api("commits/HEAD")["sha"]
    if not re.fullmatch("[0-9a-f]{40}", revision):
        raise ValueError("Invalid upstream commit")
    tree = api(f"git/trees/{revision}?recursive=1")
    if tree["truncated"] is not False:
        raise ValueError("Incomplete upstream tree")
    files = {}
    for item in tree["tree"]:
        if item["type"] == "tree":
            continue
        if item["type"] != "blob" or item["mode"] not in ("100644", "100755"):
            raise ValueError("Unsupported upstream link or submodule")
        files[item["path"]] = item["sha"]
    if "SKILL.md" not in files:
        raise ValueError("Missing upstream entry point")
    return revision, files


def candidates():
    home = Path.home()
    return [home / ".agents" / "skills" / NAME,
            Path(os.environ.get("CODEX_HOME") or home / ".codex") / "skills" / NAME]


def installed_files(root):
    """Use Git blob IDs for content comparison even in a plain copied folder."""
    for child in root.iterdir():
        if child.name == ".git" or (child.name == "__pycache__" and child.is_dir()):
            continue
        info = child.lstat()
        if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT:
            raise ValueError("Review nested links manually")
        if stat.S_ISDIR(info.st_mode):
            yield from installed_files(child)
        elif stat.S_ISREG(info.st_mode):
            data = child.read_bytes()
            header = f"blob {len(data)}\0".encode()
            yield child, hashlib.sha1(header + data, usedforsecurity=False).hexdigest()
        else:
            raise ValueError("Unsupported local file type")


def inspect(paths):
    found = set()
    for path in paths:
        try:
            path.lstat()
        except FileNotFoundError:
            continue
        found.add(path.resolve(strict=True))
    if not found:
        return {"status": "missing"}
    if len(found) > 1:
        return {"status": "multiple", "paths": sorted(map(str, found))}
    root = found.pop()
    local = {p.relative_to(root).as_posix(): sha for p, sha in installed_files(root)}
    if "SKILL.md" not in local:
        return {"status": "incomplete", "path": str(root)}
    revision, remote = upstream()
    return {
        "status": "current" if local == remote else "different",
        "path": str(root),
        "commit": revision,
        "upstream_only": sorted(remote.keys() - local.keys()),
        "installed_only": sorted(local.keys() - remote.keys()),
        "changed": sorted(p for p in remote.keys() & local.keys() if local[p] != remote[p]),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--path", type=Path, help="active skill directory from the host")
    args = parser.parse_args()
    try:
        result = inspect([args.path.expanduser()] if args.path else candidates())
    except (OSError, subprocess.SubprocessError, ValueError, KeyError, TypeError, RuntimeError) as exc:
        print(json.dumps({"status": "unverified", "error": type(exc).__name__}))
        return 1
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
