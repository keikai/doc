#!/usr/bin/env python3
"""Bounded literal queries against the bundled, versioned public API index."""
import argparse
from pathlib import Path
import re
import sys

INDEX = Path(__file__).resolve().parent.parent / 'references/api-index.md'


def member_name(line):
    return 'new' if line.startswith('new ') else line.split('(', 1)[0].rsplit('.', 1)[-1].strip()


def query(index, version, types=(), members=()):
    text = index.read_text(encoding='utf-8')
    indexed = re.search(r'^# Axyra Sheets API index [—-] (\S+)', text)
    if not indexed or indexed.group(1) != version:
        actual = indexed.group(1) if indexed else 'unknown'
        raise ValueError(f'Index version {actual} differs from resolved {version}; inspect the relevant member on the resolved JAR.')
    lines = text.splitlines()
    declarations = {}
    for line in lines:
        match = re.match(r'^(\S+) :: .* in (\S+)', line)
        if match:
            name, package = match.groups()
            declarations[name] = (line, package + '.' + name)
    selected = []
    if not types and not members:
        raise ValueError('Specify a type or a member; an unfiltered index dump is not supported.')
    for requested in types:
        requested = requested.replace('$', '.')
        found = [name for name, (_, full) in declarations.items() if requested in (name, full)]
        if len(found) != 1:
            raise ValueError(f'Type {requested!r} not found uniquely in the index; use its exact public type name. Missing entries do not prove unsupported behavior.')
        if found[0] not in selected:
            selected.append(found[0])
    if not types:
        selected = list(declarations)
    matches = []
    owners = []
    for line in lines:
        for name in selected:
            if line.startswith(name + '.'):
                member = re.split(r'[ (]', line[len(name) + 1:], maxsplit=1)[0]
                if '.' in member or ' :: ' in line:
                    continue  # A nested type owns its own members.
            elif line.startswith('new ' + name + '('):
                member = 'new'
            else:
                continue
            if not members or member in members:
                matches.append(line)
                if name not in owners:
                    owners.append(name)
            break
    return [declarations[name][0] for name in (selected if types else owners)], matches


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--version', required=True, help='Version resolved by the project')
    parser.add_argument('--type', action='append', default=[], dest='types', help='Exact type; omit to discover the owner of a named member. Use Outer.Inner for nested types.')
    parser.add_argument('--member', action='append', default=[], help='Exact member name; repeat as needed, or use new for constructors')
    parser.add_argument('--offset', type=int, default=0)
    parser.add_argument('--limit', type=int, default=30, help='Maximum member lines per page (1–80)')
    args = parser.parse_args(argv)
    if args.offset < 0 or not 1 <= args.limit <= 80:
        parser.error('offset must be nonnegative and limit must be between 1 and 80')
    try:
        declarations, matches = query(INDEX, args.version, args.types, args.member)
    except (OSError, ValueError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    print(f'Source: {INDEX.name}; version: {args.version}; matches: {len(matches)}')
    page = matches[args.offset:args.offset + args.limit]
    if not args.types:
        declarations = [d for d in declarations if any(line.startswith(d.split(' :: ',1)[0]+'.') or line.startswith('new '+d.split(' :: ',1)[0]+'(') for line in page)]
    for line in declarations:
        print(line)
    if not matches:
        print('No matching member in this index. Check spelling, then inspect the relevant type on the resolved JAR; this is not evidence of unsupported behavior.', file=sys.stderr)
        return 1
    end = min(len(matches), args.offset + args.limit)
    for line in matches[args.offset:end]:
        print(line)
    if args.offset < len(matches):
        print(f'Shown: {args.offset + 1}–{end} of {len(matches)}')
    else:
        print(f'Offset {args.offset} is beyond {len(matches)} matches.', file=sys.stderr)
        return 2
    if end < len(matches):
        print(f'More matches: narrow --member or use --offset {end}.')
    missing = sorted(set(args.member) - {member_name(line) for line in matches})
    if missing:
        print('Members absent from this query: '+', '.join(missing)+'. Check spelling or scope; absence is not proof of unsupported behavior.',file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
