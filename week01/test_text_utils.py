import pytest
from text_utilis import normalize_output, contains_refusal, word_count

def test_normalize_strips_edges() :
    assert normalize_output(" hello ") == "hello"

def test_normalize_collapses_inner_whitespace() :
    assert normalize_output("a b\n\nc") == "a b c"