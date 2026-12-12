import pytest
from generator.structure.rendering import find_placeholders, render_template

def test_strict_raises_on_missing_key():
    with pytest.raises(ValueError, match="replaceCommandParameters"):
        render_template("x = ${replaceCommandParameters}", {})


def test_strict_passes_when_complete():
    assert render_template("x = ${a}", {"a": "1"}) == "x = 1"


def test_escaped_dollar_is_not_a_placeholder():
    assert find_placeholders("cost: $$5 and ${a}") == {"a"}


def test_lenient_allows_missing():
    assert render_template("${a}", {}, strict=False) == "${a}"