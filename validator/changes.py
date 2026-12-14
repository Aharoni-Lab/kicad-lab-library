"""Which symbols a change added, modified or removed.

A ``.kicad_sym`` file holds a whole library, so a pull request that adds
one part touches a file with dozens of others. The PR report and the
renders should show only the parts the change is about. This module
compares each top-level ``(symbol ...)`` node in the working tree with
the same file at a git base revision.

Nodes are compared after parsing, so re-indentation or reordering of
whole symbols does not count as a change; any change inside a symbol
(a property, a pin, a graphic) does.
"""
from __future__ import annotations

import subprocess
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional

from validator.sexpr import parse_sexpr


@dataclass
class SymbolChanges:
    """Symbol names in one file, by kind of change, each in file order."""
    added: List[str] = field(default_factory=list)
    modified: List[str] = field(default_factory=list)
    removed: List[str] = field(default_factory=list)
    changed: List[str] = field(default_factory=list)  # added + modified, in new-file order


def symbol_nodes(text: str) -> Dict[str, list]:
    """Map each top-level symbol name to its parsed node, in file order."""
    tree = parse_sexpr(text)
    nodes: Dict[str, list] = {}
    for node in tree:
        if isinstance(node, list) and len(node) >= 2 and node[0] == 'symbol':
            nodes[node[1]] = node
    return nodes


def diff_symbol_text(old_text: Optional[str], new_text: str) -> SymbolChanges:
    """Compare two versions of a ``.kicad_sym`` file.

    *old_text* is None for a file the base revision does not have: every
    symbol in it is then added. An old version that no longer parses is
    treated the same way, since nothing in it can be matched.
    """
    new = symbol_nodes(new_text)
    old: Dict[str, list] = {}
    if old_text is not None:
        try:
            old = symbol_nodes(old_text)
        except ValueError:
            old = {}
    changes = SymbolChanges()
    for name, node in new.items():
        if name not in old:
            changes.added.append(name)
        elif old[name] != node:
            changes.modified.append(name)
        else:
            continue
        changes.changed.append(name)
    changes.removed = [name for name in old if name not in new]
    return changes


def file_at_revision(repo_root: Path, rev: str, path: Path) -> Optional[str]:
    """Text of *path* at git revision *rev*, or None if it did not exist there.

    Raises :class:`RuntimeError` if *rev* itself is not a known revision,
    so a typo or a shallow clone is reported instead of making every
    symbol look new.
    """
    check = subprocess.run(
        ['git', 'rev-parse', '--verify', '--quiet', f'{rev}^{{commit}}'],
        cwd=repo_root, capture_output=True, text=True,
    )
    if check.returncode != 0:
        raise RuntimeError(
            f"Base revision {rev!r} not found (shallow clone? fetch-depth: 0 is needed)"
        )
    rel = Path(path).resolve().relative_to(Path(repo_root).resolve()).as_posix()
    shown = subprocess.run(
        ['git', 'show', f'{rev}:{rel}'],
        cwd=repo_root, capture_output=True, text=True, encoding='utf-8',
    )
    if shown.returncode != 0:
        return None
    return shown.stdout


def symbol_changes(repo_root: Path, rev: str, path: Path) -> SymbolChanges:
    """Symbols added, modified and removed in *path* since revision *rev*."""
    new_text = Path(path).read_text(encoding='utf-8')
    return diff_symbol_text(file_at_revision(repo_root, rev, path), new_text)
