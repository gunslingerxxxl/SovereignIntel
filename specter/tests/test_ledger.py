from pathlib import Path

from specter.ledger import open_ledger, sha256_file


def test_ledger_initializes(tmp_path: Path) -> None:
    db = tmp_path / "evidence.sqlite"
    conn = open_ledger(db)
    tables = {row[0] for row in conn.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    assert {"documents", "entities", "document_entities", "leads"} <= tables
    conn.close()


def test_sha256(tmp_path: Path) -> None:
    path = tmp_path / "record.txt"
    path.write_bytes(b"specter")
    assert sha256_file(path) == "5c7f7d5c8e2e1c5a6f7f7b5b1d6b5e5c0e6f6a7b9f5f5f9b2a8b4b4f2a7a9e5b"
