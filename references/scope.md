# Research scope and contract

Read at startup with [execution limits](execution-limits.md). This document owns scope, confirmation, sampling-plan setup, and artifact locations. It does not define the execution budget or evidence acceptance.

## Two entry points

- **Emerging-topic discovery:** start from current observed signals, develop candidates, compare attention, needs, and supply, then explain recommendations and exclusions. Do not require a topic first or substitute familiar model-generated ideas for discovery.
- **Specified direction:** convert an idea, audience, problem, industry, technology, or existing candidate into answerable questions. Verified existing materials may satisfy stages; an unpopular idea is still researchable and evidence may reject it.

Support content, tutorials, services, software, mixed forms, or an undecided delivery form. A research report is not a commitment to build a product. Solo-business feasibility is an optional context. Do not preselect an agent platform, cloud provider, account, or deployment architecture.

## Establish the contract

Use information already supplied, then present a concise scope summary for correction. Clarify only missing conditions that materially affect the object, evidence coverage, or decision. Combine necessary questions; revenue goals and other nonblocking unknowns may remain unknown. Reuse valid confirmations and the user's chosen approval gates rather than creating a questionnaire or a gate at every stage.

Record the decision, a few required questions, intended product/service forms, audience, target market, source languages/regions, selected platforms or supplied materials, period, language, resources, budget, deliverables, and completion criteria. Distinguish user-specified/confirmed settings, skill defaults, proposed settings, and unknowns. Confirmation does not turn unknown facts into known facts. A later proposal does not revoke unrelated earlier approval.

Defaults and boundaries:

- B2C is an orientation, not an industry restriction; distinguish users, buyers, and decision-makers for B2B questions.
- The primary source window is the previous year; [collection.md](collection.md) defines source dates and eligibility.
- Markets and source languages are unspecified until established. Conversation/output language does not identify the market.
- Audience age does not establish student status, occupation, purchasing role, or lifestyle. Do not infer demographics from appearance, handles, tone, or interests.
- Entertainment, aesthetics, creation, collecting, companionship, belonging, efficiency, cost, and risk may all be legitimate value. Do not force every interest into a pain point.
- Revenue goals, when supplied, need currency, period, and revenue versus profit. Their absence does not block exploration.

## Budget-aware sampling plan

Before promising coverage, compare the remaining collection allowance with the cost of finding, reading, dating, deduplicating, and analyzing each source type. Recommend only the platforms necessary for the decision; do not automatically select the full candidate pool. Use a small relevant access test when authorized, not an invented seconds-per-case estimate.

The collection reference target remains 20–30 qualified cases per selected platform, with a hard maximum of 30. A smaller study-specific target is legitimate when proposed explicitly in the contract and accepted through its confirmation method. Supplied-material studies use their actual corpus rather than platform quotas. Do not silently reduce an already confirmed platform, audience, or target. If coverage cannot fit the budget, propose a focused scope or disclose the likely shortfall before collection; an established time/access stop still permits limited delivery without a new approval gate. Do not promise representative market coverage from a small purposeful sample.

## Artifact locations

- Resolve the user-specified `project_root`, otherwise the current project's actual root. A non-Git project is valid; do not initialize Git merely for research. Never use the skill installation or a previous project as the output root by default.
- `artifact_root` is project-relative, default `.market/`. Reject absolute paths, parent traversal, and resolved symlinks escaping the project. Do not invent another root to bypass this boundary.
- Create `artifact_root/research/YYYYMMDD-HHMMSS-topic-slug/` in the specified timezone, otherwise the environment timezone, otherwise UTC. Record it; sanitize the slug and add a suffix on collision. Only an explicit continuation/revision reuses a study. Different projects do not share runs.
- Use an existing designated requirements record as the source of confirmation status. Otherwise use `artifact_root/requirements.md`, separated by research ID. Input snapshots reference that record rather than independently changing settings.
- Save source notes, analyses, necessary handoffs/checks/operations, and `report.html` in the study directory. Reusable tool notes may live in `artifact_root/tool-notes/`. Create only needed files; do not require a schema or multiple report formats.
- File numbering and version handoffs follow [team.md](team.md). Optional team configuration remains in its own managed locations, as described in [team-integration.md](team-integration.md).

Recheck material scope changes with the user. Do not narrow discovery to a single familiar keyword, author, or event without explaining exclusions. Topic relevance, creator self-description, and verified audience fit remain separate.
