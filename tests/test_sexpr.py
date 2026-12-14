"""Tests for the shared S-expression parser.

These tests ensure:
- Valid S-expressions parse into correct nested structures
- Quoted strings (including escaped quotes) are handled
- Unbalanced parentheses produce clear errors
- Empty input is rejected
"""
from __future__ import annotations

import pytest

from validator.sexpr import parse_kicad_file, parse_sexpr


class TestBasicParsing:
    def test_simple_nested(self):
        """Simple nested S-expression should produce correct list structure."""
        result = parse_sexpr('(foo (bar "baz"))')
        assert result == ['foo', ['bar', 'baz']]

    def test_bare_tokens(self):
        """Bare (unquoted) tokens should be returned as strings."""
        result = parse_sexpr('(version 7)')
        assert result == ['version', '7']

    def test_multiple_children(self):
        """Multiple child groups at the same level."""
        result = parse_sexpr('(root (a 1) (b 2))')
        assert result == ['root', ['a', '1'], ['b', '2']]

    def test_deeply_nested(self):
        """Deeply nested structures should parse correctly."""
        result = parse_sexpr('(a (b (c "deep")))')
        assert result == ['a', ['b', ['c', 'deep']]]


class TestQuotedStrings:
    def test_quoted_string_value(self):
        """Quoted string contents should be extracted without quotes."""
        result = parse_sexpr('(name "hello world")')
        assert result == ['name', 'hello world']

    def test_escaped_quotes(self):
        """Escaped quotes inside strings should be unescaped."""
        result = parse_sexpr(r'(name "say \"hi\"")')
        assert result == ['name', 'say "hi"']

    def test_empty_quoted_string(self):
        """Empty quoted string should produce empty string token."""
        result = parse_sexpr('(value "")')
        assert result == ['value', '']


class TestErrorHandling:
    def test_unbalanced_open(self):
        """Unbalanced open parenthesis should raise ValueError."""
        with pytest.raises(ValueError, match="unbalanced"):
            parse_sexpr('(foo (bar)')

    def test_unbalanced_close(self):
        """Unbalanced close parenthesis should raise ValueError."""
        with pytest.raises(ValueError, match="unbalanced"):
            parse_sexpr('(foo) )')

    def test_stray_close_with_balanced_count(self):
        """A stray ')' plus a missing final ')' balance the counts; the
        parser must still refuse instead of dropping what follows."""
        with pytest.raises(ValueError, match="unbalanced"):
            parse_sexpr('(lib (symbol "A")) (symbol "B"')

    def test_empty_input(self):
        """Empty input should raise ValueError."""
        with pytest.raises(ValueError, match="Empty"):
            parse_sexpr('')

    def test_whitespace_only(self):
        """Whitespace-only input should raise ValueError."""
        with pytest.raises(ValueError, match="Empty"):
            parse_sexpr('   \n\t  ')


class TestEscapeHandling:
    def test_escaped_backslash(self):
        result = parse_sexpr(r'(path "C:\\Users\\foo")')
        assert result == ['path', 'C:\\Users\\foo']

    def test_escaped_backslash_before_quote(self):
        result = parse_sexpr(r'(val "end\\\"")')
        assert result == ['val', 'end\\"']

    def test_backslash_at_end(self):
        result = parse_sexpr(r'(val "trailing\\")')
        assert result == ['val', 'trailing\\']


class TestKicadFormats:
    def test_library_table(self):
        """Should parse a minimal KiCad library table."""
        text = """(sym_lib_table
  (version 7)
  (lib (name "TestLib")(type "KiCad")(uri "/path/to/lib")(options "")(descr "Test"))
)"""
        result = parse_sexpr(text)
        assert result[0] == 'sym_lib_table'
        assert result[1] == ['version', '7']
        assert result[2][0] == 'lib'

    def test_symbol_file(self):
        """Should parse a minimal KiCad symbol structure."""
        text = """(kicad_symbol_lib
  (version 20241209)
  (symbol "R"
    (property "Reference" "R")
    (property "Value" "R")
  )
)"""
        result = parse_sexpr(text)
        assert result[0] == 'kicad_symbol_lib'
        # Find the symbol node
        symbol = [n for n in result if isinstance(n, list) and n[0] == 'symbol'][0]
        assert symbol[1] == 'R'


class TestTokenizerEdgeCases:
    def test_quoted_paren_value_parses(self):
        """A quoted value of "(" or ")" must not corrupt the paren balance."""
        from validator.sexpr import parse_kicad_file, parse_sexpr
        tree = parse_sexpr('(node (property "Name" "(") (property "Other" ")"))')
        assert tree[0] == 'node'
        assert tree[1] == ['property', 'Name', '(']
        assert tree[2] == ['property', 'Other', ')']

    def test_unterminated_string_raises(self):
        """A quoted string with no closing quote must raise, not be
        silently consumed to end of file."""
        import pytest
        from validator.sexpr import parse_kicad_file, parse_sexpr
        with pytest.raises(ValueError, match="Unterminated"):
            parse_sexpr('(node (property "Name))')


class TestParseKicadFile:
    def test_expected_root(self):
        assert parse_kicad_file('(kicad_symbol_lib (version 1))', 'kicad_symbol_lib')[0] == 'kicad_symbol_lib'

    def test_wrong_root_raises(self):
        with pytest.raises(ValueError, match="footprint"):
            parse_kicad_file('(footprint "X" (layer "F.Cu"))', 'kicad_symbol_lib')

    def test_several_top_level_forms_raise(self):
        with pytest.raises(ValueError, match="2 top-level items"):
            parse_kicad_file('(kicad_symbol_lib) (kicad_symbol_lib)', 'kicad_symbol_lib')

    def test_any_of_several_roots(self):
        assert parse_kicad_file('(fp_lib_table (version 7))', 'sym_lib_table', 'fp_lib_table')

    def test_bare_root_keyword_without_paren_raises(self):
        with pytest.raises(ValueError, match="top-level items"):
            parse_kicad_file('kicad_symbol_lib (symbol "A")', 'kicad_symbol_lib')
