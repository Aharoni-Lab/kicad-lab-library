"""Tests for finding the symbols a change added, modified or removed.

The PR report lists only these, so a wrong answer either hides a changed
part from review or buries it among every other part in the library.
"""
from __future__ import annotations

import subprocess

import pytest

from validator.changes import diff_symbol_text, symbol_changes

OLD = '''(kicad_symbol_lib (version 20251024)
  (symbol "Keep" (property "Value" "Keep") (pin passive line (at 0 0 0) (length 2.54) (number "1")))
  (symbol "Edit" (property "Value" "Edit"))
  (symbol "Gone" (property "Value" "Gone"))
)'''

NEW = '''(kicad_symbol_lib (version 20251024)
  (symbol "New" (property "Value" "New"))
  (symbol "Edit" (property "Value" "Edited"))
  (symbol "Keep"
    (property "Value" "Keep")
    (pin passive line (at 0 0 0) (length 2.54) (number "1")))
)'''


def test_added_modified_removed():
    c = diff_symbol_text(OLD, NEW)
    assert c.added == ['New']
    assert c.modified == ['Edit']
    assert c.removed == ['Gone']
    assert c.changed == ['New', 'Edit']  # new-file order


def test_reformatting_and_reordering_is_not_a_change():
    assert diff_symbol_text(OLD, NEW).changed.count('Keep') == 0


def test_new_file_has_every_symbol_added():
    c = diff_symbol_text(None, NEW)
    assert c.added == ['New', 'Edit', 'Keep']
    assert c.removed == []


def test_unparseable_old_version_counts_everything_as_added():
    c = diff_symbol_text('(kicad_symbol_lib (symbol "X"', NEW)
    assert c.added == ['New', 'Edit', 'Keep']


@pytest.fixture
def git_repo(tmp_path):
    def git(*args):
        subprocess.run(['git', *args], cwd=tmp_path, check=True, capture_output=True)
    git('init', '-q')
    git('config', 'user.email', 'test@example.com')
    git('config', 'user.name', 'Test')
    (tmp_path / 'symbols').mkdir()
    lib = tmp_path / 'symbols' / 'AharoniLab_Test.kicad_sym'
    lib.write_text(OLD)
    git('add', '.')
    git('commit', '-q', '-m', 'base')
    lib.write_text(NEW)
    return tmp_path, lib


def test_symbol_changes_against_git_revision(git_repo):
    root, lib = git_repo
    c = symbol_changes(root, 'HEAD', lib)
    assert (c.added, c.modified, c.removed) == (['New'], ['Edit'], ['Gone'])


def test_file_missing_at_base_is_all_added(git_repo):
    root, _ = git_repo
    other = root / 'symbols' / 'AharoniLab_Other.kicad_sym'
    other.write_text(NEW)
    assert symbol_changes(root, 'HEAD', other).added == ['New', 'Edit', 'Keep']


def test_unknown_base_revision_raises(git_repo):
    root, lib = git_repo
    with pytest.raises(RuntimeError, match='not found'):
        symbol_changes(root, 'no-such-rev', lib)
