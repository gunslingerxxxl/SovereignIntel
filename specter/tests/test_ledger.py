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
    assert sha256_file(path) == "1b2ee055072ad7f68c05a828393967d407ea160383daae962112166979008bac"
