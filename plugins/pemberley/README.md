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
only the ad accounts you connect to it, and changes nothing before you
approve. You connect accounts and pay on pemberley.ai, so Claude never sees
your passwords or keys. The [Privacy Policy](https://pemberley.ai/privacy)
says what is kept and for how long.

To stop, run `claude plugin uninstall pemberley@pemberley`. What you saved
stays in your Pemberley account.

## Help

Write to support@pemberley.ai. Report a security problem
[privately](https://github.com/1howardcapital/pemberley-plugin/security/advisories/new).
