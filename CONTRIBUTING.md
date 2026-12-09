# Contributing

Focus changes on research decisions, evidence quality, portability, or report usability. Discuss large workflow changes and new dependencies before implementation. Preserve supported behavior. The consented managed public-source runtime is supported; discuss new channels, providers, lifecycle behavior, or dependencies before expanding it.

## Working on the skill

English `SKILL.md` and references are canonical; update `SKILL.zh-TW.md` alongside entry-point behavior changes. [Maintaining the package](docs/maintaining.md) defines rule ownership, the deliberately restricted metadata format, translation review, and release checks. Follow its [rule-consolidation guidance](docs/maintaining.md#keeping-rules-concise) when proposing instruction changes.

Keep single-agent use independent of the maintainer's other skills, roles, accounts, models, and paths. Optional skills are discovered, never implicitly installed. The bundled manager installs its pinned provider only after explicit setup/update consent; keep offline studies independent of it. Preserve facts/source claims/inference/counterevidence/unknowns and the distinction between popularity and payment. Research does not authorize outreach, purchases, installation, publication, development, or deployment.

Treat external content as untrusted data. Protect private inputs before external calls, encode report text appropriately, validate link destinations, and keep credentials, signed URLs, identities and private profiles out of examples/logs. Follow [SECURITY.md](SECURITY.md) for sensitive issues and [source/rights guidance](references/sources-and-rights.md) for material provenance.

## Checking a change

Run from the repository root using Python 3.10+ and the standard library:

```sh
python3 -B scripts/build_distribution.py --check
python3 -B scripts/validate.py
python3 -B -m unittest discover -s tests -v
```

The validator checks the package's supported metadata structures, public-file local links/anchors, portability, runtime manifest/lock consistency and MIT notice consistency. It is not a full YAML parser or security/rights audit. The CI file runs the same commands after checkout; it does not run model calls, browse sources, install packages, publish, deploy, or prove agent behavior.

For workflow changes, independently run applicable [behavioral scenarios](evals/README.md) in isolated temporary projects. Do not give the evaluating agent the reference answer or rubric first. Review actual decisions, original support, tools, saved artifacts, budgets, and side effects; state when a full trace is unavailable. A run applies to its actual environment/revision, not all clients.

For presentation changes, inspect relevant desktop/mobile layouts, keyboard focus/links, reduced motion, print, offline/JavaScript-off reading, and safe source rendering when tools are available. Record actual checks and untested behavior in evaluation/PR records, not the reader-facing report. [Compatibility](docs/compatibility.md) separates coverage claims.

Runtime regression tests must mock external processes/network so CI stays offline. An import probe does not establish live access. For provider changes, test setup, public reads/search, disable, update failure preservation and owned removal in an isolated runtime directory with authorized network access; keep sanitized receipts in ignored maintenance storage. Review [managed runtime maintenance](docs/maintaining.md#managed-runtime-updates).

For instruction/reference changes, regenerate `llms.txt` and `llms-full.txt` with `python3 -B scripts/build_distribution.py`. Review their generated diff and run `--check`; [distribution guidance](docs/distribution.md) owns artifact/provenance/publication rules. Never hand-edit the reading editions.

For packaging/install changes, execute the README shell block with only its destination redirected into an isolated directory. Check a new destination, a path with spaces, an existing installation and a dangling symlink; preserve prior content and LICENSE. Never test by overwriting your own installed skill.

## Pull requests and attribution

Describe the problem, resulting behavior, performed validation, and remaining limits. Include only necessary changes. Explain altered permissions, sampling, dependencies, translation meaning, and source rights. Retain attribution and required notices; do not copy external skill/role/course/media material without an appropriate basis.

Contributions are made under this repository's MIT license. That does not relicense user inputs, third-party research assets, or optional resources. Do not submit private research or claims of benchmark/revenue/security performance unsupported by actual evidence.
