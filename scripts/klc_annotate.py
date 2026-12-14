#!/usr/bin/env python3
"""Turn KLC checker output into GitHub Actions annotations.

CI runs the kicad-library-utils checkers inside collapsed ``::group::``
blocks, so a violation was only visible after expanding each file's group.
This reads the checker's verbose, uncoloured output (``-v --nocolor``) on
stdin and prints one ``::error`` (or ``::warning``) line per violated rule
per component, which GitHub shows in the run summary and on the file.

Usage (in CI):
    check_symbol.py FILE --nocolor -v ... | python scripts/klc_annotate.py FILE [--warning]
"""
from __future__ import annotations

import argparse
import re
import sys
from typing import Dict, Iterable, List, Tuple

_CHECKING = re.compile(r"^Checking (?:symbol|component|footprint) '([^']*)'")
_VIOLATING = re.compile(r"^\s+Violating (\S+)")
# Verbose detail lines are indented further than the "Violating" lines;
# the first one repeats the rule title ("... - F9.1 - https://...").
_DETAIL = re.compile(r"^\s{4,}(\S.*)$")


def parse(lines: Iterable[str]) -> List[Tuple[str, str, List[str]]]:
    """Return (component, rule, details) for each violated rule, in order."""
    found: Dict[Tuple[str, str], List[str]] = {}
    component = ''
    rule = ''
    for raw in lines:
        line = raw.rstrip('\n')
        m = _CHECKING.match(line)
        if m:
            component, rule = m.group(1), ''
            continue
        m = _VIOLATING.match(line)
        if m:
            rule = m.group(1)
            found.setdefault((component, rule), [])
            continue
        m = _DETAIL.match(line)
        if m and rule:
            text = m.group(1).strip()
            if f" - {rule} -" in text or text.startswith('https://klc.kicad.org/'):
                continue  # the rule's title line, which may wrap before its URL
            details = found[(component, rule)]
            if text not in details:
                details.append(text)
    return [(c, r, d) for (c, r), d in found.items()]


def _escape(text: str) -> str:
    """Escape a message for a workflow command (GitHub's rules)."""
    return text.replace('%', '%25').replace('\r', '%0D').replace('\n', '%0A')


def _escape_property(text: str) -> str:
    return _escape(text).replace(':', '%3A').replace(',', '%2C')


def annotations(
    lines: Iterable[str], path: str, level: str = 'error', ignore: Iterable[str] = (),
) -> List[str]:
    skip = set(ignore)
    out = []
    for component, rule, details in parse(lines):
        if rule in skip:
            continue
        message = f"{component}: violates KLC {rule}"
        if details:
            message += " - " + "; ".join(details)
        out.append(
            f"::{level} file={_escape_property(path)},title={_escape_property('KLC ' + rule)}"
            f"::{_escape(message)}"
        )
    return out


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    parser.add_argument('path', help="Library file the output is about")
    parser.add_argument('--warning', action='store_true',
                        help="Emit warnings instead of errors")
    parser.add_argument('--ignore', default='',
                        help="Comma-separated rules not to annotate (e.g. F9.3)")
    args = parser.parse_args(argv)
    ignore = [r.strip() for r in args.ignore.split(',') if r.strip()]
    for line in annotations(sys.stdin, args.path, 'warning' if args.warning else 'error', ignore):
        print(line)
    return 0


if __name__ == '__main__':
    sys.exit(main())
