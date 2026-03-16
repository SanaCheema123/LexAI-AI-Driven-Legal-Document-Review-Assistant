"""tests/unit/test_document_parser.py"""
import pytest
from pathlib import Path
from backend.core.document_parser import DocumentParser


@pytest.fixture
def parser():
    return DocumentParser()


@pytest.fixture
def sample_txt(tmp_path):
    f = tmp_path / "sample.txt"
    f.write_text("This is a test legal agreement.\nParty A and Party B agree to the following terms.")
    return f


def test_parse_txt(parser, sample_txt):
    result = parser.parse(sample_txt)
    assert "text" in result
    assert "metadata" in result
    assert "agreement" in result["text"]
    assert result["metadata"]["extension"] == ".txt"
    assert result["metadata"]["word_count"] > 0


def test_parse_missing_file(parser):
    with pytest.raises(FileNotFoundError):
        parser.parse("/nonexistent/file.txt")


def test_parse_unsupported_type(parser, tmp_path):
    f = tmp_path / "test.csv"
    f.write_text("a,b,c")
    with pytest.raises(ValueError):
        parser.parse(f)
