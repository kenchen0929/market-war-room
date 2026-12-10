# First local A/B research pilot

- Date: 2026-12-10 (Asia/Taipei).
- Task: compare direct agent research with explicit loading of the public release, using one shared brief and independent fresh conversation histories.
- Roles: coordinator, independent A researcher, independent B researcher, and a separate post-run evaluator. No cross-arm findings were supplied during research.

## Challenges

- Runtime model identifier, reasoning effort, token usage and billing were not exposed. Both researchers inherited the same settings; hidden backend identity could not be independently verified.
- Shared global instructions, skill catalog descriptions and historical summaries remained visible. Fresh conversation histories were available, but same-host filesystem separation relied on instructions.
- B encountered public package web errors and a shell DNS failure. A encountered two administrative summary-format failures.
- Both arms relied on a narrow product community for audience evidence; anonymous authors' US residency and exact thread dates were not verified.

## Resolution and decisions

- Used separate temporary artifact directories and identical public research tools. B downloaded the public v0.1.0 ZIP, verified SHA-256, and explicitly read its Skill entry and necessary references. No provider, dependency or global installation was required.
- Preserved original reports, source ledgers, raw public receipts, the complete release package and SHA-256 manifests. A separate evaluator read 18 original sources after both arms completed; originals remained unchanged.
- Retained all artifacts in ignored `.local/ab-tests/2026-12-10-first-pilot/`. Operational records remain separate from reader-facing reports and are not a public archive.
- Did not edit the Skill, change global configuration, commit, push, publish or deploy.

## Observed result and validation

- A completed recorded research/report/checks in 3m55s. B took 6m38s total, including 1m08s package acquisition/entry loading; later reference loading overlapped its conservative 5m30s research interval. These are observed wall times, not pure causal effects or billing estimates.
- The evaluator rated coverage, evidence quality and decision value as comparable. B was modestly clearer on exception handling and reversal conditions; A supplied more executable proposed validation thresholds and lower visible time cost. No overall Skill superiority was established.
- Both reports passed bounded static structure/private-marker checks, and copied reports matched their sealed originals. No browser rendering, live product test, payment test, representative market survey or independent security audit was performed.

## Tools and reusable case

- Fresh collaboration contexts without inherited conversation turns supported a practical local pilot; they did not remove shared system/developer context.
- Public web search/read, clock checkpoints, public release metadata, archive checksums and standard-library artifact checks provided inspectable evidence without a private integration or provider setup.
- A useful generalized case is separating observable output differences from instruction causality, source-sampling differences and setup/network cost. Evidence: internal comparison, citation audit, per-arm operations and sealed manifests in the ignored archive above.

## Evidence-backed learning suggestions

- Prefer a small extension to existing evidence fields: separate source-date confidence, total eligible materials, recent demand materials and directly grounded geographic demand. Both arms had ten materials but only three/two coarse recent demand threads and no verified individual US residency. Suggested classification: proposal requiring review, not an automatic standard-library change.
- Make validation proposals executable through audience, baseline, observations and stop rules; label invented thresholds as decisions with rationale. B lacked operational thresholds; A supplied numbers without calibration. Suggested classification: proposal requiring review.
- Test a shorter loading route for bounded topic studies before changing routing instructions. B's reference reading and one truncated read added observable burden, but network acquisition and sampling effects were not separated. Suggested classification: retain as a case until repeated.
- No change was written to the shared skills library. The next experiment should repeat paired briefs across topics, distinguish initial/cached setup, and use report labels hidden from the evaluator where practical. A fixed-corpus comparison can separately test analysis quality.

## Repository checks

Distribution freshness and package validation passed; all 84 standard-library tests passed. These check the unchanged package and the added retrospective, not the factual accuracy of the research. Original-file integrity, primary-report equality and local Markdown links passed separately. No browser or live finance service verification was added.
