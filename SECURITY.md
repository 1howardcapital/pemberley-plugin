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

### Changes

Nobody can push to `main`, its owner included. Every change is a pull request
that must pass the tests, code scanning and the dependency check before it is
merged. A change from anyone but the owner also needs the owner's review.

### Secrets and credentials

The repository holds none. Its workflows use none beyond the short-lived
token GitHub gives each run, which can only read unless a job says otherwise.
GitHub refuses a push that contains a known kind of key. If a secret ever got
in, it would be revoked and replaced that day, then removed.

### Dependencies

The plugin has none. The workflows use a few GitHub Actions, each fixed to an
exact commit and updated by Dependabot.

- Every change is checked. A pull request is blocked if it adds a malicious
  dependency, one with a known vulnerability of any severity, low included,
  or one whose licence is not on the approved list in
  [`dependencies.yml`](.github/workflows/dependencies.yml).
- A dependency already in use can turn out to have a vulnerability or an
  unapproved license. It must be fixed or replaced within 30 days, whether
  rated critical, high, medium or low, and always before a release.
- The one exception is a vulnerability that is not exploitable here. It must
  be declared, with the reason, where the alert is dismissed.

### Code scanning (SAST)

CodeQL reads every change. Critical, high, medium and low severity findings
must all be fixed before merging. The one exception is a finding that is not
exploitable here, dismissed with the reason written down.

### Releases

Only the release workflow makes one, from a commit on `main`. A release and
its tag can't be changed afterwards. The [README](README.md#releases) says
how to check one.
