# Security

## Report a problem

Tell us privately, never in a public issue:

- [Report it on GitHub](https://github.com/1howardcapital/pemberley-plugin/security/advisories/new)
  (best), or
- write to support@pemberley.ai with "Security" in the subject.

Say what you found, how to reproduce it and what it could lead to. Reports
about Pemberley's server or website are welcome by the same two ways.

## What happens next

| When | What we do |
|---|---|
| Within 7 days | Reply, and say whether we can reproduce it |
| Within 30 days | Release a fix, or tell you why it needs longer |
| Once it is fixed, and within 90 days | Publish a [security advisory](https://github.com/1howardcapital/pemberley-plugin/security/advisories), crediting you if you like |

We take no action against anyone who looks for problems in good faith, uses
only their own accounts, and gives us this time before going public.

## Which versions get fixes

The newest release. [Every advisory](https://github.com/1howardcapital/pemberley-plugin/security/advisories)
names the versions it touches.

## How this repository is kept safe

**Changes.** Nobody can push to `main`, its owner included. Every change is a
pull request that passes the tests, code scanning and the dependency check.
A change from anyone but the owner also needs the owner's review.

**Secrets.** The repository holds none and its workflows use none beyond the
short-lived token GitHub gives each run. GitHub refuses a push that contains
a known kind of key. If one ever got in, it would be revoked and replaced
that day, then removed.

**Dependencies.** The plugin has none. The workflows use a few GitHub
Actions, each fixed to an exact commit and updated by Dependabot. A pull
request is blocked if it adds a dependency that is known to be malicious,
has a known vulnerability of any severity, or has a licence outside the list
in [`.github/workflows/dependencies.yml`](.github/workflows/dependencies.yml).
A vulnerability found later in one already in use is fixed within 30 days,
and always before the next release.

**Code scanning.** CodeQL reads every change. One with an open alert can't be
merged until the alert is fixed, or dismissed with a written reason because
it isn't exploitable here.

**Releases.** Only the release workflow makes one, from a commit on `main`.
A release and its tag can't be changed afterwards. The
[README](README.md#releases) says how to check one.
