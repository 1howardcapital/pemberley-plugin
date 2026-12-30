# Pemberley for Claude

[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/1howardcapital/pemberley-plugin/badge)](https://scorecard.dev/viewer/?uri=github.com/1howardcapital/pemberley-plugin)

A plugin that lets your own Claude plan, launch and run a business's
marketing with [Pemberley](https://pemberley.ai). Making a plan is free and
needs no account.

## Add it to Claude Code

```bash
claude plugin install pemberley --marketplace 1howardcapital/pemberley-plugin
```

This needs Claude Code 2.1.292 or later. On an older version, run
`claude plugin marketplace add 1howardcapital/pemberley-plugin` first, then
`claude plugin install pemberley@pemberley`.

Then ask for a marketing plan in your own words, or type
`/pemberley:marketing`. When a step needs your Pemberley account, sign in
from `/mcp`. To remove the plugin, run
`claude plugin uninstall pemberley@pemberley`.

In the Claude app, add it from [pemberley.ai/claude](https://pemberley.ai/claude).

**[What it can do, what it costs, and what it reads and keeps](plugins/pemberley/README.md)**

## What is here

| | |
|---|---|
| [`plugins/pemberley/`](plugins/pemberley) | The plugin: all that an install puts on your computer |
| [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json) | What makes this repository installable |
| [`tests/`](tests) | The checks every change must pass |
| [`docs/design.md`](docs/design.md) | How the parts work together, and what could go wrong |

This is the project's only public repository. Pemberley's server is not open
source.

## Releases

Each [release](https://github.com/1howardcapital/pemberley-plugin/releases)
has a version number, notes, the plugin as a zip and a signed statement of
where the zip was built. To check a zip you downloaded:

```bash
gh attestation verify pemberley-0.1.2.zip \
  --repo 1howardcapital/pemberley-plugin \
  --signer-workflow 1howardcapital/pemberley-plugin/.github/workflows/release.yml
```

It passes only if this repository's own release workflow built that exact
file. Nothing else publishes a release.

## Support

The newest release is supported, with fixes and security updates, until the
next one is out. From then on the older one gets neither. Claude Code brings
you the newest when you run `claude plugin update pemberley@pemberley`.

## Help, ideas and security

- A question or an idea: [open an issue](https://github.com/1howardcapital/pemberley-plugin/issues),
  or write to support@pemberley.ai
- A security problem: [SECURITY.md](SECURITY.md)
- A change: [CONTRIBUTING.md](CONTRIBUTING.md)

[MIT licence](LICENSE)
