# Optional team integration

Only read/apply after the user chooses team execution. This package does not bundle or install a coordinator, role library, or native agent configuration. [team.md](team.md) still owns shared handoffs and dependencies.

## Discover and configure

Resolve the exact currently available `call-agent-team` skill and a user-provided compatible role library (for example `agency-agents-zh`). Do not assume a personal path, public repository, fixed model, or particular runtime. If a dependency is unavailable, disclose the impact; do not silently replace a requested team with one agent.

Use the integration's current catalog and read the selected role files fully, including hashes and generated assignment snapshots. Suggested responsibilities are:

| Responsibility | Example role ID | Research reference |
|---|---|---|
| Signals, sampling, comparable attention | market-signal-researcher | [collection.md](collection.md) |
| External industry, competitors, substitutes | product-trend-researcher | [industry-competition.md](industry-competition.md) |
| Audience value, requests, payment distinctions | product-feedback-synthesizer | [audience-needs.md](audience-needs.md) |
| Selected content and mechanisms | content-mechanism-analyst | [content-mechanisms.md](content-mechanisms.md) |
| Resources, opportunity, and feasibility | business-strategist | [opportunity-feasibility.md](opportunity-feasibility.md) |

Role IDs are examples, not required names or a fixed worker count. Do not force a role with mandatory conflicting responsibilities into a task by appending opposite instructions. Add or replace roles through the integration's authorized setup process; do not edit the upstream library during routine research.

Follow its setup preview/approval, apply, static verification, runtime readiness, and execution-start gates. Existing valid confirmation may be reused; setup approval is not start approval. Resolve stale assignments or conflicting native instructions in authorized configuration before delegation, rather than trying to override them with a prompt. Preserve manual edits and user-selected model/permission settings. If the native interface cannot select custom roles, disclose role-guidance mode; do not claim TOML model/tool/sandbox overrides took effect.

## Readiness and delegation

Role files, skill bindings, live worker handles, native role loading, and usable source tools are separate observations. Verify required material access or an actual source-data handoff using small authorized checks. A role, ended turn, panel label, or tool name does not establish READY/STANDBY. Recheck affected hashes, permissions, capabilities, and live handles on resume. Apply [tool-readiness.md](tool-readiness.md).

The main agent remains sole coordinator. Map each required question to an owner, collaborating responsibilities, output file, and acceptance. Allocate one master corpus/quota owner per platform, and unique analysis filenames before dispatch. Persistent project task IDs do not reset with each study; record their mapping to local `t` files. Do not create a second task engine.

Dispatch includes actual inputs/version, mode, scope, platform/case unit, shared deadlines and remaining allowance, file ownership, exact skill/reference paths, material requirements, acceptance, progress contract, and handoff destination. Pass an already authorized optional tool context once rather than asking the user for every worker. A message/file not actually delivered is not a handoff. Send corrections to affected downstream workers when sources, totals, topic mappings, or accepted versions change.

Keep integration-managed `.codex/agents/` and `agent-team/` in their designated locations; research artifacts reference their sole originals. Use the integration's setup, readiness, and task-observability records, without manual rewriting of generated manifests or state copies in the artifact directory. Report current tasks, capability evidence, limits, real observed activity, and next actions; do not promise host UI labels.

## Shared tools and boundaries

One operator owns a shared browser at a time and preserves other work's tabs. By default the main agent operates Computer Use directly. Delegate only if useful and the worker's access to the actual target is verified. A worker's failed access does not establish main-agent failure. Do not force a model/reasoning setting or alter global configuration to unlock work.

Independent work may run concurrently; dependent conclusions wait for accepted evidence. All workers share [execution limits](execution-limits.md). Stop and collect saved outputs at the reserve/deadline; never wait for every worker to complete a quota. The main agent checks original support and reader content, routes disagreements and bounded follow-ups, and distinguishes accepted handoff from full coverage or user confirmation.
