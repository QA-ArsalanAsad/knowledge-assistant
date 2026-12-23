from kassist.ingest import read_file
from kassist.ingest import find_documents
import pytest

# test that we can return a full file with tmp_path as an example
def test_read_file(tmp_path):
    file = tmp_path / "some.txt"
    file.write_text("Something\ntest", encoding="utf-8")
    assert read_file(file) == "Something\ntest"
    
# test that if no file exists we get a fileNotFoundError
def test_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        read_file(tmp_path / "missing.txt")

# test that we return valid documents in a folder
def test_find_docs(tmp_path):
    text_file = tmp_path / "some.txt"
    text_file.write_text("test", encoding="utf-8")

    md_file = tmp_path / "some.md"
    md_file.write_text("another\ntest", encoding="utf-8")

    jpg_file = tmp_path / "some.jpg"
    jpg_file.write_text("another\ntest", encoding="utf-8")
    assert find_documents(tmp_path) == [md_file, text_file]