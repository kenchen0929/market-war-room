# Project guidance

Follow [CONTRIBUTING.md](CONTRIBUTING.md) for development and validation, and
[the maintenance guide](docs/maintaining.md) for rule ownership and consolidation.

## Git identity and publication

- The intended GitHub owner and authenticated account are `kenchen0929`.
  Verify the actual repository, branch, working tree, and applicable instructions
  before making changes. Preserve unrelated work.
- Before a commit, check the effective author and committer identities against
  the maintainer-approved local configuration. Keep private email addresses,
  credential paths, and machine-specific settings out of public files.
- Before GitHub writes, verify the actual tool account and destination. CLI,
  SSH/HTTPS, connectors, and browsers have separate authentication. Stop on a
  mismatch; do not switch accounts or change global settings implicitly.
- Before every push, verify all push URLs, the authenticated Git account,
  owner/repository, server-reported visibility, branch, and push scope. Present
  those details and wait for explicit confirmation for that push; changed
  destinations or scope require new confirmation.
- Initialization and local edits do not authorize commits, remote repository
  creation, publication, or deployment. Before first publication, review the
  actual file list and history for private material and third-party rights.
  After authorized external writes, read back and report the remote result.
