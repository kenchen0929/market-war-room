# Task retrospective — Distribution and cloud reading

Internal maintenance record, separate from reader-facing research reports. Detailed execution receipts remain in ignored local storage.

- Date (Asia/Taipei): 2026-12-07
- Project: market-war-room
- Task: provide a reproducible local installation package, a cloud reading edition and a deliberately scoped Pages publication route.

## Challenge and resolution

An instruction-only ZIP would omit the managed provider and its notices. Concatenating references would also leave relative links ambiguous and local filesystem/tool assumptions misleading in ordinary cloud conversations. The generator now builds from explicit inputs, preserves the runtime/rights files, namespaces anchors, rewrites included reference links and supplies a capability adapter without weakening research rules.

## Decisions

The reading guide and source instructions share one maintained rule set. ZIPs/site outputs stay ignored while the generated root text editions are freshness-checked in CI. Build metadata identifies the source commit and modified-tree status; release builds refuse modified sources. Publication is separate from an ordinary merge: Pages requires explicit dispatch on main, and Release/tag creation remains an explicit action. Only a white-listed site artifact is deployed.

## Tools and evidence

Python standard-library ZIP/hash/path handling and unittest provide deterministic builds and adversarial input/output checks. Official GitHub Pages action commits were resolved from upstream and pinned; no action implementation is bundled. The installed optional Playwright driver was incomplete, so visual inspection used the in-app browser against the local allowlisted site instead of installing tools or using the user's existing browser. Detailed check results belong in private maintenance receipts.

## Reusable learning

- A guide upload is reference access, not tool installation or durable instruction priority. Existing packaging guidance should distinguish those promises.
- Retaining original relative links in a concatenated file can create false dependencies. The distribution regressions verify anchor uniqueness and internal resolution.
- Rebuilding an allowlisted site must remove stale generated output; an adversarial extra file is explicitly excluded on rebuild.
- These are evidence-backed improvements to existing distribution/skill practices, not a proposal to create another global skill. No global skill/config was modified.

## Follow-up

Actual Claude Code research, cloud-provider behavior, clean-commit release downloads and hosted Pages readback require their own observations. Local artifacts and local browser inspection do not establish publication or cross-client behavioral compatibility.
