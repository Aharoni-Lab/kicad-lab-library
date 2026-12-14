"""Tests for scripts/klc_annotate.py, which turns KLC checker output into
GitHub annotations so violations show without expanding collapsed groups."""
from __future__ import annotations

import klc_annotate as ka

SYMBOL_OUTPUT = """\
Checking component 'AharoniLab_Switch:PTS810':
  Violating S5.2 - https://klc.kicad.org/symbol/s5/s5.2/
    Footprint filters should match all appropriate footprints - S5.2 -
    https://klc.kicad.org/symbol/s5/s5.2/
    Minuses and underscores in footprint filter 'SW_SPST*' should be escaped
  Violating S6.2 - https://klc.kicad.org/symbol/s6/s6.2/
    Symbol fields and metadata filled out as required - S6.2 - https://klc.kicad.org/symbol/s6/s6.2/
    Found a unexpected property with the name MPN
Checking component 'AharoniLab_Switch:Clean':
"""

FOOTPRINT_OUTPUT = """\
Checking footprint 'Coax_Conn_U.FL':
  Violating F9.1 - https://klc.kicad.org/footprint/f9/f9.1/
  Violating F9.1 - https://klc.kicad.org/footprint/f9/f9.1/
    Footprint meta-data is filled in as appropriate - F9.1 - https://klc.kicad.org/footprint/f9/f9.1/
    Value label 'U.FL-R-SMT-1(10)' does not match filename 'Coax_Conn_U.FL'
  Violating F9.3 - https://klc.kicad.org/footprint/f9/f9.3/
"""


def test_one_annotation_per_component_and_rule():
    lines = ka.annotations(SYMBOL_OUTPUT.splitlines(True), "symbols/AharoniLab_Switch.kicad_sym")
    assert len(lines) == 2
    assert lines[0].startswith("::error file=symbols/AharoniLab_Switch.kicad_sym,title=KLC S5.2::")
    assert "AharoniLab_Switch:PTS810: violates KLC S5.2 - Minuses and underscores" in lines[0]
    assert "Found a unexpected property with the name MPN" in lines[1]


def test_rule_title_and_wrapped_url_are_dropped():
    text = "\n".join(ka.annotations(SYMBOL_OUTPUT.splitlines(True), "x"))
    assert "should match all appropriate footprints" not in text
    assert "https://klc.kicad.org" not in text


def test_repeated_violating_lines_collapse():
    lines = ka.annotations(FOOTPRINT_OUTPUT.splitlines(True), "fp.kicad_mod")
    f91 = [l for l in lines if "KLC F9.1" in l]
    assert len(f91) == 1
    assert "Value label 'U.FL-R-SMT-1(10)' does not match" in f91[0]


def test_warning_level_and_ignored_rules():
    lines = ka.annotations(FOOTPRINT_OUTPUT.splitlines(True), "fp.kicad_mod", "warning", ["F9.3"])
    assert len(lines) == 1 and lines[0].startswith("::warning ")


def test_clean_output_gives_nothing():
    assert ka.annotations(["Checking footprint 'X':\n"], "fp.kicad_mod") == []


def test_command_properties_are_escaped():
    out = ka.annotations(["Checking footprint 'A':\n", "  Violating F9.1 - u\n",
                          "    100% wrong, really\n"], "dir,with:odd.kicad_mod")
    assert out[0].startswith("::error file=dir%2Cwith%3Aodd.kicad_mod,")
    assert "100%25 wrong" in out[0]
