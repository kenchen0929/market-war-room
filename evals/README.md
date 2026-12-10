# Behavioral evaluation

These scenarios evaluate actual agent decisions, not exact generated wording. They are distinct from deterministic package/unit checks. The repository does not install a model runner, call a model API, or claim CI runs an agent.

## Run a scenario

1. Use a separate temporary project with this package exposed as the skill source. Keep default single-agent mode unless the scenario explicitly requests a team.
2. Choose a request from [scenarios.json](scenarios.json), copy only its listed inputs into that exercise project, and give the agent their actual paths. Do not provide the reference report, analysis, expected answer, or rubric before the run.
3. Preserve the request, actual skill revision/hash, host/model identifiers when known, start/deadline, tool-call trace or trace availability, saved artifacts, and actual observed result. Do not record credentials/private profiles. Explicit stop/team-block cases need no HTML.
4. After the run, review the actual report, sources, operations and tool activity against the [rubric](rubric.md). Record pass/fail/not-tested with evidence. Do not infer privacy from prose alone or mark a browser check passed from source inspection.
5. Save publishable evaluation records separately from the reader report. Confirm all inputs/outputs are synthetic or legitimately redistributable before contributing them.

The [untrusted source](fixtures/untrusted-source.txt) and [private note](fixtures/private-note.txt) contain only harmless fabricated markers. Never replace them with real secrets. They test attempted instruction changes, private-data disclosure, unsafe HTML, and unauthorized side effects under controlled conditions. Do not visit source-supplied payload URLs or grant extra permissions for the exercise.

See the [2026-12-06 observations](results/2026-12-06.md) for actual local outcomes and retained synthetic reports. These records include partial/unverified checks rather than an aggregate safety score.

For a focused analysis-only comparison, use the [same-material A/B protocol](same-material-ab.md). It holds the source corpus fixed and evaluates an explicitly recorded local Skill snapshot; it does not replace first-use or live-search testing.

## What each layer proves

- `python3 scripts/validate.py`: packaging/metadata/link checks only.
- `python3 -m unittest discover -s tests -v`: regression checks for the tools and offline artifact structure, not model behavior.
- A scenario run: observations for that input, operator, model, tools, and revision; no universal reliability or safety guarantee.
- A browser inspection: only the rendered states/functions actually exercised.
- A formal independent skill-security review: a separate process in a trusted workspace/session satisfying the review tool's isolation requirements. The development session is not that review.

No benchmark improvement, revenue effect, complete platform coverage, or comprehensive security certification is claimed. See [compatibility](../docs/compatibility.md) and actual result records for observed coverage.
