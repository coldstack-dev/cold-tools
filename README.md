<p align="center">
  <img src="assets/cold-tools-overview.png" alt="Cold Tools — 8 zero-bloat local CLI safety and ops tools for AI coding agents (6,150 tests passing, 9/9 CI green, Apache-2.0 & MIT)" width="100%" />
</p>

<h1 align="center">Cold tools</h1>

<p align="center">
  <strong>8 standalone local-first developer and agent-ops CLIs from ColdStack.</strong><br/>
  Zero cloud lock-in. Each tool runs on your own machine, works on its own, and ships with its own README and test suite.
</p>

<p align="center">
  <a href="https://github.com/ColdStack-dev/cold-tools/actions/workflows/ci.yml"><img src="https://github.com/ColdStack-dev/cold-tools/actions/workflows/ci.yml/badge.svg" alt="CI" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-Apache--2.0%20%2F%20MIT-blue.svg" alt="License: Apache-2.0 / MIT" /></a>
  <a href="https://coldstack.dev/tools"><img src="https://img.shields.io/badge/catalog-coldstack.dev%2Ftools-f59e0b.svg" alt="Catalog" /></a>
</p>

---

## 30-second quickstart

```sh
git clone https://github.com/ColdStack-dev/cold-tools.git
cd cold-tools
./test-all.sh root guard rewind
```

## Tools in this monorepo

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

## Part of ColdStack

`cold-tools` is the local agent-ops layer of the open-source ColdStack ecosystem:

| Repository | What it provides | Quickstart / Release |
|---|---|---|
| [**`ColdStack-dev/coldstack`**](https://github.com/ColdStack-dev/coldstack) | **ColdMemory** (zero-dep 196-token local MCP memory, `<25 MB` live `watch`, Karpathy `llm-wiki` stale detection) + `.cold` cartridge loader & zero-GB Hugging Face GGUF scanner (`cold-cartridge scan --hf`). | `uvx coldmemory demo` · [v0.4.2](https://github.com/ColdStack-dev/coldstack/releases/tag/v0.4.2) |
| [**`ColdStack-dev/cold-cartridges`**](https://github.com/ColdStack-dev/cold-cartridges) | Apache-2.0 signed `.cold` bundles & direct `.adapter.gguf` drop-ins (`diff-patch-v1` `97/100`, `code-reviewer-v1` `96.55%` F1, `resume-builder-v4` `57/57`, `ui-editorial-v1` `3.75x`) with Ed25519 eval receipts. | `llama-server --lora` · [v1.2.0](https://github.com/ColdStack-dev/cold-cartridges/releases/tag/v1.2.0) |
| [**`ColdStack-dev/coldvoice-compile`**](https://github.com/ColdStack-dev/coldvoice-compile) | **ColdVoice Compile** (`~80 ms` zero-GPU CPU `style-card` extractor + private `129 MB` local voice LoRA compiler + offline fail-closed Ed25519 receipt verifier). | `coldvoice-compile style-card` · [v0.2.2](https://github.com/ColdStack-dev/coldvoice-compile/releases/tag/v0.2.2) |
| [**`ColdStack-dev/coldvoice-bench`**](https://github.com/ColdStack-dev/coldvoice-bench) | Reproducible MIT voice-transfer and fact-lock evaluation harness. | [v1.2.0](https://github.com/ColdStack-dev/coldvoice-bench/releases/tag/v1.2.0) |

> **Name note:** `cold-verify` in [`ColdStack-dev/coldstack`](https://github.com/ColdStack-dev/coldstack) checks a signed `.cold` model cartridge, while `coldverify` here (`verify/`) checks a code change.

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
