#!/usr/bin/env python3
"""Check that KiCad itself loads every library file in the repository.

The lab validator and the KLC checkers parse only what they look for, so a
file can pass both while KiCad refuses it, and then the whole library
disappears from KiCad. That has happened twice: a symbol text missing its
rotation angle, and a footprint token KiCad 10 does not know.

This script plots every symbol library and footprint library with
``kicad-cli`` and checks that each symbol and footprint the files contain
was actually plotted. It does not trust kicad-cli's exit code alone: in CI
a library that failed to load printed nothing and the step still passed.

Usage:
    python scripts/check_kicad_load.py                          # kicad-cli on PATH
    python scripts/check_kicad_load.py --kicad-cli "docker run --rm -v $PWD:/repo -w /repo kicad/kicad:10.0 kicad-cli"

Paths passed to kicad-cli are relative to the repository root, so a
containerised kicad-cli must run with the repository as its working
directory. Exits 1 if anything failed to load.
"""
from __future__ import annotations

import argparse
import os
import re
import shlex
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import List, Sequence, Set

_REPO_ROOT = Path(__file__).resolve().parent.parent
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

_PLOTTED_SYMBOL = re.compile(r"Plotting symbol '([^']*)'")
_PLOTTED_FOOTPRINT = re.compile(r"Plotting footprint '([^']*)'")


def symbol_names(path: Path) -> Set[str]:
    """Top-level symbol names in a ``.kicad_sym`` file, as the lab parser reads them."""
    from validator.sexpr import parse_sexpr

    tree = parse_sexpr(path.read_text(encoding='utf-8'))
    return {
        node[1] for node in tree
        if isinstance(node, list) and len(node) >= 2 and node[0] == 'symbol'
    }


def footprint_names(pretty_dir: Path) -> Set[str]:
    """Footprint names in a ``.pretty`` folder (KiCad names them by file)."""
    return {p.stem for p in pretty_dir.glob('*.kicad_mod')}


def _run(cmd: Sequence[str]) -> subprocess.CompletedProcess:
    return subprocess.run(
        list(cmd), cwd=_REPO_ROOT, capture_output=True, text=True,
        encoding='utf-8', errors='replace',
    )


def check_library(
    kicad_cli: List[str], kind: str, rel_path: str, expected: Set[str], output: str,
) -> List[str]:
    """Plot one library; return one problem line per failure (empty if it loaded)."""
    pattern = _PLOTTED_SYMBOL if kind == 'sym' else _PLOTTED_FOOTPRINT
    proc = _run(kicad_cli + [kind, 'export', 'svg', '--output', output, rel_path])
    text = proc.stdout + proc.stderr
    plotted = set(pattern.findall(text))
    problems: List[str] = []
    missing = sorted(expected - plotted)
    if missing:
        shown = ', '.join(missing[:10]) + (' ...' if len(missing) > 10 else '')
        problems.append(
            f"{rel_path}: KiCad did not load {len(missing)} of {len(expected)} "
            f"item(s): {shown}"
        )
    if proc.returncode != 0:
        tail = ' | '.join(
            line for line in text.splitlines()
            if line.strip() and 'couldn\'t be created' not in line
        )[-300:]
        problems.append(f"{rel_path}: kicad-cli exited {proc.returncode}: {tail}")
    return problems


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    parser.add_argument(
        '--kicad-cli', default=os.environ.get('KICAD_CLI', 'kicad-cli'),
        help="kicad-cli command, split like a shell would (default: $KICAD_CLI or kicad-cli)",
    )
    parser.add_argument(
        '--output', default=None,
        help="Directory for the throwaway SVGs, relative to the repository "
             "root (default: a temporary directory inside it)",
    )
    args = parser.parse_args(argv)
    kicad_cli = shlex.split(args.kicad_cli)

    jobs = []
    for path in sorted((_REPO_ROOT / 'symbols').glob('*.kicad_sym')):
        try:
            names = symbol_names(path)
        except ValueError as exc:
            jobs.append(('error', path, f"cannot be parsed: {exc}"))
            continue
        jobs.append(('sym', path, names))
    for pretty in sorted((_REPO_ROOT / 'footprints').glob('*.pretty')):
        names = footprint_names(pretty)
        if names:
            jobs.append(('fp', pretty, names))

    with tempfile.TemporaryDirectory(dir=_REPO_ROOT, prefix='.kicad-load-') as tmp:
        output = args.output or Path(tmp).name
        (_REPO_ROOT / output).mkdir(parents=True, exist_ok=True)
        # A containerised kicad-cli may run as another user.
        os.chmod(_REPO_ROOT / output, 0o777)

        problems: List[str] = []
        for kind, path, payload in jobs:
            rel = path.relative_to(_REPO_ROOT).as_posix()
            if kind == 'error':
                found = [f"{rel}: {payload}"]
            else:
                found = check_library(kicad_cli, kind, rel, payload, output)
            status = 'FAIL' if found else 'ok'
            count = '' if kind == 'error' else f" ({len(payload)})"
            print(f"{status}: {rel}{count}")
            for line in found:
                problems.append(line)
                if os.environ.get('GITHUB_ACTIONS'):
                    print(f"::error file={rel}::{line}")

    if problems:
        print(f"\n{len(problems)} problem(s): KiCad 10 cannot load these files as committed.")
        for line in problems:
            print(f"  - {line}")
        return 1
    print(f"\nKiCad loaded all {len(jobs)} libraries.")
    return 0


if __name__ == '__main__':
    sys.exit(main())
