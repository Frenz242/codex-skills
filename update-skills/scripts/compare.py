#!/usr/bin/env python3
"""Read-only inventory and full-tree comparison; never runs upstream code."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import stat


def linked(path):
    return path.is_symlink() or bool(getattr(path.lstat(), 'st_file_attributes', 0) & 0x400)


def tree(path):
    path = Path(path).resolve(strict=True)
    if not stat.S_ISREG((path / 'SKILL.md').stat().st_mode):
        raise ValueError('Missing SKILL.md')
    result = {}
    def visit(directory):
        # scandir/stat errors must propagate: an incomplete tree cannot prove currency.
        with os.scandir(directory) as entries:
            children = sorted((Path(item.path) for item in entries))
        for entry in children:
            if entry.name == '.git':
                continue
            info = entry.stat(follow_symlinks=False)
            if stat.S_ISLNK(info.st_mode) or getattr(info, 'st_file_attributes', 0) & 0x400:
                raise ValueError('Embedded link needs manual inspection: ' + str(entry))
            if stat.S_ISDIR(info.st_mode):
                visit(entry)
            elif stat.S_ISREG(info.st_mode):
                result[entry.relative_to(path).as_posix()] = {
                    'sha256': hashlib.sha256(entry.read_bytes()).hexdigest(),
                    'executable': info.st_mode & 0o111 if os.name != 'nt' else None,
                }
            else:
                raise ValueError('Unsupported file type: ' + str(entry))
    visit(path)
    return result


def compare(installed, upstream, baseline=None):
    actual, current = tree(installed), tree(upstream)
    changed = sorted(k for k in actual.keys() | current.keys() if actual.get(k) != current.get(k))
    local = [] if baseline is None else sorted(
        k for k in actual.keys() | baseline.keys() if actual.get(k) != baseline.get(k))
    return {'status': 'current' if not changed else ('locally edited' if local else 'update available'),
            'added': sorted(current.keys() - actual.keys()),
            'removed': sorted(actual.keys() - current.keys()),
            'modified': sorted(k for k in actual.keys() & current.keys() if actual[k] != current[k]),
            'local_changes': local, 'baseline_known': baseline is not None,
            'installed_files': actual, 'upstream_files': current}


def inventory(roots):
    """Roots are discovered by the caller from the host; preserve aliases as copies."""
    records = []
    for root in roots:
        root = Path(root).expanduser()
        try:
            if not root.exists() and not os.path.lexists(root):
                records.append({'path': str(root), 'status': 'root absent'})
                continue
            for path in sorted(root.iterdir()):
                try:
                    is_alias = linked(path)
                    resolved = path.resolve(strict=True)
                    if not stat.S_ISDIR(resolved.stat().st_mode):
                        continue
                    try:
                        entry_info = (resolved / 'SKILL.md').stat()
                    except FileNotFoundError:
                        continue
                    if stat.S_ISREG(entry_info.st_mode):
                        records.append({'name': path.name, 'path': str(path.absolute()),
                                        'resolved': str(resolved),
                                        'method': 'link: inspect owner' if is_alias else 'plain: inspect metadata',
                                        'status': 'discovered'})
                except (OSError, ValueError, RuntimeError) as error:
                    records.append({'name': path.name, 'path': str(path), 'status': 'not verified',
                                    'error': str(error)})
        except (OSError, ValueError, RuntimeError) as error:
            records.append({'path': str(root), 'status': 'not verified', 'error': str(error)})
    return records


def approved_actions(proposals, approvals):
    """Exact copy, source, revision and content identity are the approval boundary."""
    selected = []
    for proposal in proposals:
        if proposal in approvals:
            selected.append(proposal)
    return selected


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    inv = commands.add_parser('inventory')
    inv.add_argument('roots', nargs='+')
    diff = commands.add_parser('compare')
    diff.add_argument('installed')
    diff.add_argument('upstream')
    diff.add_argument('--baseline', help='verified original skill tree at installed revision')
    args = parser.parse_args()
    if args.command == 'inventory':
        result = inventory(args.roots)
    else:
        result = compare(args.installed, args.upstream, tree(args.baseline) if args.baseline else None)
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
