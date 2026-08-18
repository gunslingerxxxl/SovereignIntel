"""Minimal operator CLI."""

from __future__ import annotations

import argparse
from pathlib import Path

from .ledger import open_ledger, sha256_file


def main() -> None:
    parser = argparse.ArgumentParser(prog="specter")
    sub = parser.add_subparsers(dest="command", required=True)

    init = sub.add_parser("init", help="initialize an evidence ledger")
    init.add_argument("database", type=Path)

    fingerprint = sub.add_parser("fingerprint", help="SHA-256 a local document")
    fingerprint.add_argument("file", type=Path)

    args = parser.parse_args()
    if args.command == "init":
        conn = open_ledger(args.database)
        conn.close()
        print(f"initialized {args.database}")
    elif args.command == "fingerprint":
        print(sha256_file(args.file))


if __name__ == "__main__":
    main()
