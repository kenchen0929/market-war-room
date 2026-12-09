# Maintaining the package

## Canonical language and rule ownership

English `SKILL.md` and English research references are the maintained public edition. `SKILL.zh-TW.md` is its Traditional Chinese entry-point translation, not a separate workflow. Update both entry points in the same change when triggers, routes, defaults, boundaries, or stage meanings change. Keep metadata equal and link destinations equivalent; semantic review is still needed because matching strings cannot prove translation fidelity.

| Rule | Authoritative definition |
|---|---|
| Decision, confirmation, feasible sampling plan and storage | [scope.md](../references/scope.md) |
| Clock, segment limits, saturation, follow-ups, stop/resume and progress | [execution-limits.md](../references/execution-limits.md) |
| File numbering, evidence versions and stage dependencies | [team.md](../references/team.md) |
| Optional role setup, readiness and delegation | [team-integration.md](../references/team-integration.md), read only in selected team mode |
| Case eligibility, dates, deduplication and metric interpretation | [collection.md](../references/collection.md) |
| Actual audience voices, contexts and payment distinctions | [audience-needs.md](../references/audience-needs.md) |
| External supply facts versus user-specific feasibility | [industry-competition.md](../references/industry-competition.md) and [opportunity-feasibility.md](../references/opportunity-feasibility.md) |
| Evidence/prose acceptance and internal/reader separation | [completion.md](../references/completion.md) |
| Presentation, charts, media and HTML use | [report instructions](../references/market-war-room-report-instructions.md) |
| Cloud host capability adaptations | [cloud-use.md](../references/cloud-use.md) |
| Distribution, generated files and publication | [distribution.md](distribution.md) |
| Managed provider lifecycle, endpoints and supported channels | [managed-runtime.md](../references/managed-runtime.md) |
| Input disclosure and external source routes | [source-routing.md](../references/source-routing.md) |
| Material reuse and external integrations | [sources-and-rights.md](../references/sources-and-rights.md) |

## Keeping rules concise

Before adding a rule, check its authoritative definition above. If an existing rule already covers the case, clarify that rule only when needed and put the concrete example or regression scenario in `examples/`, `tests/`, or `evals/`. Add a runtime rule only for an uncovered, reusable decision boundary; place it in the owning reference and merge overlapping wording there. References may briefly state an invariant for context but should link its complete definition instead of copying it.

Review changes for duplicated requirements and case-specific exceptions. Remove superseded wording while preserving stage-specific criteria, counters, alternative explanations, budget precedence, and authorization gates. A shorter document must retain the same intended behavior.

## Validator format

`scripts/validate.py` intentionally validates the exact subset this repository uses, without a third-party YAML dependency. Skill frontmatter is a flat string map with unique `name`, `description`, `license` keys. Plain strings and JSON-style double-quoted or YAML single-quoted strings are supported; YAML multiline values, tags, aliases, collections, non-string scalars and unknown keys are rejected.

`agents/openai.yaml` supports one `interface` mapping with exactly two-space-indented string fields `display_name`, `short_description`, and `default_prompt`. Required values, short-description length, and the skill mention are checked. This is not a general YAML parser. Adding policy/tool-dependency mappings requires extending validation deliberately or adopting a separately authorized development parser; do not silently accept unsupported structures.

The validator recursively checks public text files, including translated entries, nested docs/examples/evals, and Markdown local links/anchors outside fenced code blocks. It excludes private/generated directories listed in the code. It checks MIT notice presence and the declared license, not authorship, every legal obligation, every secret format, external link availability, HTML semantics, or malicious-code safety. It reads no required file through an out-of-package symlink. The standard-library tests use temporary package copies and synthetic failures.

## Release preparation

1. Run the [contributor checks](../CONTRIBUTING.md#checking-a-change) and applicable independent scenarios/browser checks.
2. Inspect the public file manifest for private outputs, credentials, access URLs, unlicensed material, and stray generated files. `.gitignore` is not a rights/privacy review.
3. Update [CHANGELOG.md](../CHANGELOG.md), the [compatibility record](compatibility.md), provenance and scenario evidence for actual changes. Keep tests outside reader-facing reports.
4. Confirm installation with the documented shell block with only its destination redirected to an isolated directory, including an existing destination. Retain LICENSE in distributed copies.
5. Review the pinned official [actions/checkout release](https://github.com/actions/checkout/releases/tag/v6.1.0) before changing the CI commit. The configured workflow uses read-only repository permission, no persisted checkout credentials, no install/model calls, and no privileged pull_request_target event. A local pass does not establish success for a hosted run of the relevant commit.
6. Create/commit/push/tag/publish only under the maintainer's actual authorization and account/destination rules. A local draft version or CI file is not a published release. No automation pushes, creates releases or merges. The separate Pages workflow deploys only after explicit dispatch on `main`; review its publication scope before enabling it.

Retain original attribution for any real third-party contribution. Add specific license notices when needed rather than a blanket assertion that every external artifact is MIT.

## Optional browser check

When a working Playwright installation and browser already exist, run `python3 scripts/check_report_browser.py` against the included offline example. It installs nothing; an absent dependency/browser must be reported rather than automatically downloaded. `--browser-executable` can select an existing compatible executable, and `--output-dir` selects local check artifacts. The default output is ignored `.local/browser-checks/`.

This checker assumes the included example's semantic regions and selectors, not arbitrary HTML. It uses an offline isolated browser context, denies outgoing page requests, and checks both JavaScript-off reading and a separate enabled-JavaScript load. Do not use it as a general untrusted-file sandbox or claim complete privacy/security. Captures contain report text, so do not publish captures from private research. A host may require approval to launch an existing browser; preserve its policy and do not disable system security to make checks pass.

## Managed runtime updates

The manager uses [upstream.json](../runtime/upstream.json) as its reviewed source manifest. `update --yes` installs the version packaged with the skill; it never follows upstream `main` or updates the skill itself. The upstream integration calls selected private Python methods, so an upstream change requires an explicit compatibility review even when its version number appears compatible.

To prepare an update: inspect the exact upstream commit, source/build metadata, dependency declarations, license and selected methods. Update [dependencies.in](../runtime/dependencies.in) to include all upstream declared dependencies and the pinned build backend plus the worker CA bundle. With an already available `uv`, regenerate the universal lock for wheel-only installation:

```sh
uv pip compile runtime/dependencies.in --universal --python-version 3.10 --generate-hashes --no-header --no-emit-index-url --output-file runtime/dependencies.lock.txt --no-python-downloads
```

Review resolved versions, markers, hashes, licenses and supported wheels. Recompute the archive, dependency-lock and upstream-notice SHA-256 fields, retain the full notice, and run isolated lifecycle/import/live checks before shipping the change. Network dependency resolution is a deliberate maintenance operation, never CI or research startup. The lock is an integrity pin, not an assertion that dependencies are vulnerability-free. Do not redistribute built environments without reviewing their complete licensing obligations. Retain the previous release until the candidate passes its import probe and activates atomically; failed updates must preserve it. Provider content/network tests remain separate from import and package validation.
