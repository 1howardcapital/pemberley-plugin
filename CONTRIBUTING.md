# Contributing

Questions, ideas and changes are welcome. For anything larger than a small
fix, [open an issue](https://github.com/1howardcapital/pemberley-plugin/issues)
first, so we can agree on it before you do the work.

## Make a change

1. Fork the repository and make your change on a branch.
2. Build and test it, as below.
3. Commit with `git commit --signoff`. The line it adds says you have the
   right to contribute the change under this project's licence, as the
   [Developer Certificate of Origin](https://developercertificate.org) sets
   out. A pull request with an unsigned-off commit can't be merged.
4. Open a pull request that says what changes for the person using it.

## Build and test

The plugin is text, so there is nothing to compile and no library to install.
The checks need Git and Python 3.10 or later:

```bash
python3 -m unittest discover tests
```

To try it, you need [Claude Code](https://code.claude.com/docs/en/setup):

```bash
claude plugin validate plugins/pemberley
claude --plugin-dir plugins/pemberley
```

## What a change must do

- Pass every check. GitHub runs the same tests on Ubuntu for each pull
  request and each commit on `main`, with code scanning and a dependency
  check.
- Come with a test, added or updated, when it changes how the plugin is
  built or where it connects.
- Add no dependency, program, script or hook to the plugin, and no server
  but Pemberley's. The plugin is text and one address, and stays that way.
- Hold no password, key or token, in examples included.
- Be written in plain words. What the skill tells Claude is read by people
  too.

## Release a version

A maintainer raises `version` in `plugins/pemberley/.claude-plugin/plugin.json`,
adds its section to `CHANGELOG.md` in a pull request, and after the merge
tags that commit `v` and the version. The release workflow does the rest.
