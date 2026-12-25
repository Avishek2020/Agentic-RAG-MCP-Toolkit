import pytest
from src.chunking import chunk_text

def test_empty_text():
    assert chunk_text("   ") == []

def test_short_text():
    assert chunk_text("hello world", 50, 5) == ["hello world"]

def test_multiple_chunks():
    text = " ".join(f"word{i}" for i in range(100))
    assert len(chunk_text(text, 80, 10)) > 1

def test_invalid_overlap():
    with pytest.raises(ValueError):
        chunk_text("hello", 10, 10)
