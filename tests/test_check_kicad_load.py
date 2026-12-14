"""Tests for the KiCad load gate (scripts/check_kicad_load.py).

kicad-cli is replaced by a small fake that plots whatever a test tells it
to, so these run without KiCad. The gate must fail when an item is not
plotted even if kicad-cli exits 0, which is how a broken library passed
CI before.
"""
from __future__ import annotations

import sys
import textwrap

import check_kicad_load as gate

FAKE_CLI = textwrap.dedent('''
    import os, sys
    kind, path = sys.argv[1], sys.argv[-1]
    skip = set(os.environ.get("FAKE_SKIP", "").split(","))
    if kind == "sym":
        for name in os.environ.get("FAKE_SYMBOLS", "").split(","):
            if name and name not in skip:
                print(f"Plotting symbol '{name}' unit 1 to 'out/{name}_unit1.svg'")
    else:
        for name in os.environ.get("FAKE_FOOTPRINTS", "").split(","):
            if name and name not in skip:
                print(f"Plotting footprint '{name}' to 'out/{name}.svg'")
    sys.exit(int(os.environ.get("FAKE_RC", "0")))
''')


def _cli(tmp_path):
    script = tmp_path / "fake_kicad_cli.py"
    script.write_text(FAKE_CLI)
    return [sys.executable, str(script)]


def test_everything_plotted_passes(tmp_path, monkeypatch):
    monkeypatch.setenv("FAKE_SYMBOLS", "A,B")
    assert gate.check_library(_cli(tmp_path), "sym", "symbols/X.kicad_sym", {"A", "B"}, "out") == []


def test_missing_item_fails_even_with_exit_code_0(tmp_path, monkeypatch):
    monkeypatch.setenv("FAKE_SYMBOLS", "A,B")
    monkeypatch.setenv("FAKE_SKIP", "B")
    problems = gate.check_library(_cli(tmp_path), "sym", "symbols/X.kicad_sym", {"A", "B"}, "out")
    assert len(problems) == 1 and "did not load 1 of 2" in problems[0] and "B" in problems[0]


def test_nothing_plotted_fails(tmp_path, monkeypatch):
    monkeypatch.setenv("FAKE_FOOTPRINTS", "")
    problems = gate.check_library(_cli(tmp_path), "fp", "footprints/X.pretty", {"FP"}, "out")
    assert problems and "did not load 1 of 1" in problems[0]


def test_nonzero_exit_fails_even_if_everything_plotted(tmp_path, monkeypatch):
    monkeypatch.setenv("FAKE_FOOTPRINTS", "FP")
    monkeypatch.setenv("FAKE_RC", "2")
    problems = gate.check_library(_cli(tmp_path), "fp", "footprints/X.pretty", {"FP"}, "out")
    assert problems == [p for p in problems if "exited 2" in p] and problems


def test_multi_unit_symbols_count_once(tmp_path, monkeypatch):
    """A two-unit symbol prints two 'Plotting symbol' lines; names, not
    lines, are compared."""
    script = tmp_path / "fake.py"
    script.write_text(
        "print(\"Plotting symbol 'U' unit 1 to 'o/U_unit1.svg'\")\n"
        "print(\"Plotting symbol 'U' unit 2 to 'o/U_unit2.svg'\")\n"
    )
    assert gate.check_library([sys.executable, str(script)], "sym", "s.kicad_sym", {"U"}, "o") == []


def test_repository_item_names(repo_root):
    """Expected names come from the real files: every symbol library and
    footprint folder in the repository yields at least one name."""
    for path in sorted((repo_root / "symbols").glob("*.kicad_sym")):
        assert gate.symbol_names(path), path
    for pretty in sorted((repo_root / "footprints").glob("*.pretty")):
        assert gate.footprint_names(pretty) == {p.stem for p in pretty.glob("*.kicad_mod")}
