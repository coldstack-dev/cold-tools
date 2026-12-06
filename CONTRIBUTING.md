# Contributing

Pull requests are welcome for any tool in this repo. Keep each change inside one tool folder unless it really spans several.

## How

1. Open an issue first for anything bigger than a small fix.
2. Sign off every commit (`git commit -s`) to certify the [Developer Certificate of Origin](https://developercertificate.org/).
3. Run the tests for the tool you changed from its folder. Its README or CONTRIBUTING.md names the exact command and any system packages.
4. A change in behavior needs a test that fails without it.
5. CI for outside pull requests waits until a maintainer approves the run.

## Ground rules

- Tests use temporary data, fake hosts and local Git remotes. Never real machines, accounts or personal data.
- Keep tokens, private hostnames, IP addresses and personal paths out of code, fixtures and reports.
- Tools stay local first: no telemetry, and no network access a tool's README doesn't already list.
