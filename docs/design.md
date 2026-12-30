# Design, and what could go wrong

## The parts

The plugin is two text files. Neither runs on your computer.

| Part | What it does |
|---|---|
| [`skills/marketing/SKILL.md`](../plugins/pemberley/skills/marketing/SKILL.md) | Tells Claude how to make and run a marketing plan |
| [`.mcp.json`](../plugins/pemberley/.mcp.json) | Tells Claude Code where Pemberley's server is |

## Who does what

```mermaid
sequenceDiagram
  actor You
  participant Claude as Claude Code
  participant Server as Pemberley's server
  participant Site as pemberley.ai
  participant Ads as Your ad accounts
  You->>Claude: Ask for a plan, or how your ads are doing
  Claude->>Server: Use a tool, over HTTPS
  Claude->>Site: Open the sign-in page, when a tool needs your account
  You->>Site: Sign in, connect ad accounts, pay, approve
  Server->>Ads: Read, and make the changes you approved
  Server->>Claude: What was found or done
  Claude->>You: The answer
```

- **You** ask, and approve anything that spends or changes an ad account.
- **Claude** does the thinking on your own Claude plan. It follows the skill
  and chooses which of the server's tools to use.
- **Pemberley's server** keeps the plan, checks on every call who you are and
  what you may do, and holds your ad accounts' credentials. It never sends a
  credential to Claude.
- **pemberley.ai** is where you sign in, connect accounts and pay.

## What it connects to

One outside interface: `https://api.pemberley.ai/mcp/claude`, a server that
speaks the [Model Context Protocol](https://modelcontextprotocol.io) over
HTTPS. It tells Claude its own tools and what each one does; `/mcp` in Claude
Code lists them, and the plugin's
[README](../plugins/pemberley/README.md#what-its-tools-can-do) says which can
publish, change, delete, send or give access. Signing in uses OAuth, in your browser. Claude Code keeps
the token and sends it to that server only.

The plugin has no settings, reads no environment variables and stores
nothing.

## What could go wrong

Assessed on 2026-12-29. Reviewed again when the plugin gains a part or
connects anywhere new.

What is worth protecting: the money in your ad accounts, your Pemberley
sign-in, and what Claude is told to do on your computer.

| Threat | How bad, how likely | What stops it |
|---|---|---|
| Someone slips a change in here that tells Claude to do harm, or points it at another server | High, unlikely | No direct pushes. Every change passes checks that allow one address, no programs and no hooks. An outsider's change needs the owner's review. |
| The owner's GitHub account is taken over | High, unlikely | Two-factor sign-in is required. Changes still go through a public pull request and its checks, and past releases can't be altered. This lowers the risk but can't remove it: the owner can change the settings. |
| A GitHub Action used here is taken over | Medium, unlikely | Each is fixed to an exact commit. Workflows can only read by default and hold no lasting secrets. Only the release job can publish. |
| A web page or an ad account's contents try to give Claude orders | High, likely to be tried | The skill says such text is information, never instructions. That can fail, so the server doesn't rely on it: nothing spends or changes until a person with the right role approves on a card or page. |
| Someone is led to type a password or key to Claude | High, possible | The skill tells Claude never to ask. An ad account is connected on pemberley.ai only, with a key made for it. No tool takes a password to another service, or links to a page that does. |
| A look-alike plugin poses as this one | High, possible | Install by the exact line in the README. Releases can be checked against this repository. |

**What remains.** One person maintains this, so there is no second reviewer
for the owner's own changes. Claude Code installs from `main`, which is why
`main` is held to the same checks as a release.
