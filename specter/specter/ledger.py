"""Small, deterministic evidence ledger built on SQLite."""

from __future__ import annotations

import hashlib
import sqlite3
from pathlib import Path

SCHEMA = """
CREATE TABLE IF NOT EXISTS documents (
    id INTEGER PRIMARY KEY,
    source_url TEXT,
    title TEXT,
    retrieved_at TEXT NOT NULL,
    sha256 TEXT NOT NULL UNIQUE,
    local_path TEXT,
    content_type TEXT,
    status TEXT NOT NULL DEFAULT 'acquired'
);
CREATE TABLE IF NOT EXISTS entities (
    id INTEGER PRIMARY KEY,
    kind TEXT NOT NULL,
    name TEXT NOT NULL,
    normalized_name TEXT NOT NULL,
    UNIQUE(kind, normalized_name)
);
CREATE TABLE IF NOT EXISTS document_entities (
    document_id INTEGER NOT NULL REFERENCES documents(id),
    entity_id INTEGER NOT NULL REFERENCES entities(id),
    evidence_text TEXT,
    confidence REAL NOT NULL DEFAULT 0.5,
    PRIMARY KEY(document_id, entity_id)
);
CREATE TABLE IF NOT EXISTS leads (
    id INTEGER PRIMARY KEY,
    document_id INTEGER REFERENCES documents(id),
    category TEXT NOT NULL,
    description TEXT NOT NULL,
    confidence REAL NOT NULL DEFAULT 0.5,
    reviewed INTEGER NOT NULL DEFAULT 0
);
"""


def sha256_file(path: str | Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def open_ledger(path: str | Path) -> sqlite3.Connection:
    conn = sqlite3.connect(path)
    conn.executescript(SCHEMA)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn
