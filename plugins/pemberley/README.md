# Pemberley for Claude

Your own Claude plans, launches and runs a business's marketing.
[Pemberley](https://pemberley.ai) keeps the plan, works out what to expect
from it, holds the ad accounts you connect, and runs nothing before you
approve it.

## Using it

```bash
claude plugin install pemberley --marketplace 1howardcapital/pemberley-plugin
```

Start Claude Code and ask, in your own words:

- "Make a marketing plan for my shop, quillmoorcoffee.com."
- "What did my ads spend this week, and what did they bring in?"
- "Get my ads ready to launch."

You can also type `/pemberley:marketing`. Making a plan needs no account.
When a step needs your Pemberley account, sign in from `/mcp`.

## What it includes

- **A skill**, `marketing`: how to make a plan worth acting on, and how to
  run it.
- **Pemberley's server**, `https://api.pemberley.ai/mcp/claude`: the plan,
  your ad accounts, approvals and results.

It runs no program, script or hook on your computer. The one place it
connects to is Pemberley's server.

## What its tools can do

Pemberley's server gives Claude 29 tools. Fifteen only read. The others can
do this, most of it only once you have signed in:

| | What it can do for you | Tools |
|---|---|---|
| **Publish and spend** | Publish ads in the ad accounts you connect. Those accounts then charge you for them. | `launch`, `change_account` |
| **Change, pause, delete** | Change, pause or delete ads in those accounts, and upload files to them | `change_account`, `answer_change`, `place_file` |
| **Send email** | To you, with the link to a plan you save. To a colleague you name, to ask for a sign-off. To whoever must approve a launch or a change that is over your limit. | `save_plan`, `send_for_sign_off`, `launch`, `answer_change` |
| **Give access** | A colleague you ask for a sign-off can then approve flagged ads in that workspace, and nothing more | `send_for_sign_off` |
| **Use credits** | Ask for an independent check of finished work, which uses your Pemberley credits if you have any | `check_work` |
| **Save in Pemberley** | Keep your plan, what it rests on, your sales figures, new workspaces, and a note that work is finished | `start_plan`, `write_plan`, `keep_finding`, `keep_landscape`, `keep_workspaces`, `save_plan`, `add_results`, `finish_work` |

No ad is published, changed or paid for before you approve it, on
Pemberley's own card or on pemberley.ai. Claude can't approve for you. No
tool pays a bill, buys credits or moves money.

## How your ad accounts are connected

You make an API key, or an app of your own, in your own ad account. You give
it to Pemberley on pemberley.ai, on a page a tool links to. **Pemberley's
server receives that key.** It keeps it encrypted, uses it only to work in
that account for you, and never shows it to Claude.

Nothing here asks for your password to another service, or links to a page
that does. So an account that has no API can't be connected from Claude.

## What it costs

The plan is free: the thinking is your own Claude's, on your own Claude
plan. After that Pemberley takes 10% of the ad spend it runs.

When you approve a launch or a change, you choose who does the work in your
ad accounts: your own Claude, on your Claude plan, or Pemberley, on credits.
Credits also pay for pictures and video, an ad's compliance check, and the
independent check of finished work. See
[pemberley.ai/pricing](https://pemberley.ai/pricing).

## What it reads and keeps

What Claude sends to Pemberley's tools goes to Pemberley: the business you
name, its plan and ads, and what you approve. Pemberley reads and writes
only the ad accounts you connect to it, and records every call it makes to
them, which you can read. The [Privacy Policy](https://pemberley.ai/privacy)
says what is kept and for how long.

To stop, run `claude plugin uninstall pemberley@pemberley`. What you saved
stays in your Pemberley account.

## Help

Write to support@pemberley.ai. Report a security problem
[privately](https://github.com/1howardcapital/pemberley-plugin/security/advisories/new).
