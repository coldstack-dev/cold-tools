# Cold tools

Standalone developer and ops tools from ColdStack. Each one runs on your own machine, works on its own, and has its own README and tests.

| Folder | Command | What it does |
|---|---|---|
| [`guard/`](guard/) | `coldguardian` | Alert-only home lab network scanner. It finds devices and open ports, compares them with a baseline you approve, and never changes anything. |
| [`cleaner/`](cleaner/) | `coldcleaner` | Dry-run-first disk cleanup. It removes finished Git worktrees and archives scratch folders, checking each copy before deleting the original. |
| [`fix/`](fix/) | `coldfix` | Turns the mistakes coding agents repeat into rules backed by a check you can rerun. |
| [`verify/`](verify/) | `coldverify` | Runs a repo's tests and reports PASS only with before and after proof that the change fixed something. |
| [`rewind/`](rewind/) | `coldrewind` | Undo and redo for coding agents: local snapshots of files and Git state, with no network access. |
| [`release/`](release/) | `coldrelease` | Release gate that blocks leaked secrets, private paths and unverified exports before you publish a repo. |
| [`box/`](box/) | `coldbox` | CI in disposable VMs on hardware you already own, fed by a self-hosted GitHub Actions runner. |
| [`locker/`](locker/) | `hub.py` | One local hub for skills, rules, hooks and MCP configs shared by Claude Code, Codex and Cursor. |

Each tool's README covers its install steps, requirements and limits. Browse them all at [coldstack.dev/tools](https://coldstack.dev/tools).

## Looking for cartridges or memory?

The AI stack lives in [ColdStack-dev/coldstack](https://github.com/ColdStack-dev/coldstack): ColdMemory, the read-only connectors, and the `.cold` cartridge loader. Note the two similar names: `cold-verify` in that repo checks a signed `.cold` model cartridge, while `coldverify` here checks a code change.

## Run the tests

Run the root monorepo checks from the repository root:

```sh
python3 -m unittest discover -s tests -v
```

Every tool is Python with its own test folder. Run one tool's tests from its folder, for example:

```sh
cd guard
python3 -m unittest discover -s tests -v
```

Or run every suite from the repo root with `./test-all.sh`, or a few with `./test-all.sh guard rewind`. Some suites need extra system packages (such as `tar`, `zstd`, `git` or `bubblewrap`). Each tool's README or CONTRIBUTING.md lists them. The `box` suite also needs PyYAML (`pip install pyyaml`), the `verify` suite needs `jsonschema` (`pip install -r verify/requirements.txt`) and `pytest`, and four `verify` systemd-flow tests require a systemd user session (they skip automatically when unavailable).

## Known limitations

- The tools are tested on Linux. Some also run on macOS or Windows; each README says which.
- Each tool keeps its own install steps and Python version. There is no single package for the whole repo yet.
- Secret and private-data detection (in `release/`, `fix/` and `locker/`) uses patterns. It can miss secrets written as ordinary words.

## Contributing and security

See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).

## License

Apache-2.0, except `release/` and `locker/`, which stay MIT (see their own `LICENSE` files). See [LICENSE](LICENSE) and [NOTICE.txt](NOTICE.txt).
