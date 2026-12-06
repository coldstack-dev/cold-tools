# Security

## Reporting

Report vulnerabilities privately through GitHub's **Report a vulnerability** button on this repository's Security tab. Don't open a public issue. Name the tool folder in your report. We aim to reply within 7 days.

## What we treat as a vulnerability

- A tool changing, deleting or sending something its README says it never touches. Examples: `guard/` changing a device or network setting, or `cleaner/` deleting a file before its archive copy is verified.
- `release/` passing an export that still holds a secret it is documented to catch.
- `verify/` reporting PASS without the before and after evidence it promises.
- `rewind/` or `locker/` reaching the network in a mode documented as local only.
- Any tool printing a token or secret in its output or logs.

## Known limits

- Secret detection uses patterns. It can miss secrets written as ordinary words.
- Local stores (snapshots, captured errors, catalogs) are plain files readable by your OS user. Treat them as private.
