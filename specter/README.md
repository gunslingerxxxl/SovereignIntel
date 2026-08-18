# SPECTER — Public-Record Intelligence Engine

SPECTER is an auditable OSINT/FOIA research daemon for discovering, fingerprinting, extracting, and correlating **publicly accessible** records.

It is deliberately not a stealth implant. It runs as a normal user process, keeps an audit trail, respects source terms/rate limits, and never bypasses authentication or access controls.

## Design principles

- Evidence before inference.
- Preserve original documents and cryptographic hashes.
- Separate facts, claims, hypotheses, and unresolved questions.
- Treat social media and secondary sources as leads, not equivalent evidence.
- Make every transformation reproducible.
- Human review remains the final authority for consequential findings.

## Initial pipeline

`source -> acquisition -> fingerprint -> text extraction -> entity candidates -> anomaly candidates -> ledger`

The first implementation is intentionally small and dependency-light so it can run on Linux, Termux, or a conventional workstation.

## Planned modules

- `sources`: public source adapters and seed lists
- `ingest`: document acquisition and SHA-256 fingerprinting
- `extract`: text, dates, identifiers, names, organizations
- `graph`: entities and relationships
- `anomaly`: documentary gaps and statistical candidates
- `ledger`: SQLite evidence ledger
- `daemon`: scheduled polling worker
- `cli`: operator interface

## Safety boundary

SPECTER may inspect public information and user-supplied archives. It must not collect credentials, defeat access controls, intercept private communications, deploy malware, or establish covert persistence on third-party systems.
