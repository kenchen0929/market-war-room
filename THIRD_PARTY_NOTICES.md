# Third-party notices

Market War Room's original code and instructions use the [project MIT license](LICENSE). External dependencies and research material retain their own licenses and terms; the project's MIT license does not relicense them.

## Agent Reach

- Upstream: [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach).
- Reviewed source: the exact commit, archive URL and SHA-256 in [runtime/upstream.json](runtime/upstream.json).
- Version at that revision: 1.6.1.
- License: MIT, copyright **2025 Agent Eyes**, as stated by upstream.
- Full unmodified notice: [runtime/AGENT_REACH_LICENSE.txt](runtime/AGENT_REACH_LICENSE.txt).

The repository ships its own manager and adapter, the upstream notice, and pinned dependency metadata. It does not commit upstream source archives or installed environments. After explicit setup consent, the manager fetches and verifies the reviewed upstream archive and installs it in a dedicated environment. It copies the full upstream notice into that release as well as retaining installed distribution metadata. The adapter uses selected upstream Python methods; this is not an official upstream distribution, endorsement, or promise to support all upstream channels.

## Python dependencies and services

The [dependency input](runtime/dependencies.in) preserves upstream's declared requirements and adds the pinned build backend and worker CA bundle; the [hashed lock](runtime/dependencies.lock.txt) specifies the reviewed resolution. Their distributions contain their own license/notice metadata. Do not strip it or assume every dependency is MIT. The supported delivery is source instructions plus an installer, not redistribution of prebuilt venvs, wheels or containers; review all applicable obligations before distributing such artifacts.

Exa, Jina Reader, GitHub, and PyPI are external services with their own terms, limits and data practices. Attribution to Agent Reach does not grant access rights to sources, remove service conditions, or clear rights in downloaded research. See [sources and rights](references/sources-and-rights.md).
