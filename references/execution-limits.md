# Execution limits, convergence, and interruption

This is the sole detailed definition of time, collection stops, saturation, follow-up limits, resumption, and progress reporting. All stages and optional workers share it. These are instructions, not a software-enforced timer.

## Priority

User stop instructions → overall time/cost budget → tool and follow-up limits → evidence saturation → case targets.

Explicit user budgets override defaults. Budget does not authorize login, installation, purchases, external writes, or additional research scope.

## One shared elapsed-time budget

| Segment | Default maximum | Work and transition |
|---|---|---|
| Collection | 40 minutes | Contract, source/tool checks, optional team setup, collection, and external evidence needed by stages 3/5/6. Stop new collection when exhausted. |
| Analysis | 20 minutes | Stages 4–7 using saved materials. Do not reopen collection to complete a format. |
| Checking | 10 minutes | Stage 8: sources, counts, counterevidence, conclusions, and reader draft. Qualify or remove unchecked claims. |
| Preparation and delivery | 20 minutes | Stage 9: edit, produce HTML, check relevant usability, and deliver. Prioritize readable findings and sources. |

- Start the clock at the first actual execution action after authorization. Include tools, waits, recovery, and coordination. Parallel workers share one clock; neither a new stage, turn, platform, worker, nor reconnection resets it.
- Record actual start, total deadline, segment/deadline, elapsed and remaining time using an available clock. Default latest transitions are minutes 40/60/70. Earlier completion may advance a segment but unused time does not increase collection or another segment's cap.
- For a user-defined shorter run, record an explicit segment allocation and delivery reserve within that run. Never silently grant the default 90 minutes instead.
- Check time at batches, transitions, follow-ups, and before/after potentially slow tool calls. Bound timeouts and waits by the current segment and total deadline. If an uninterruptible tool overruns, stop new work on return, deliver existing material, and disclose the overrun.
- When the delivery reserve begins (20 minutes remaining under the default), stop new cases, sources, directions, and external follow-ups. Gather saved worker outputs and finish bounded analysis, checks, and delivery. Do not wait for quotas or every platform to become ready.
- Deliver before the deadline. Simplify presentation if needed. If HTML or preview is blocked, provide the saved readable draft or usable HTML and disclose what remains incomplete; do not claim the promised format or preview succeeded.
- Track cost/token ceilings only when actually specified and measurable. Stop when any applicable ceiling is reached; never invent spending figures.

## Saturation

Analyze each batch of five qualified, deduplicated cases within a direction/question. Record batch/source IDs, subtopic/source/counterevidence coverage, and whether anything would change a decision, including a batch with no such addition. Save partial batches when stopping rather than collecting to fill them.

Stop a direction after two consecutive full batches add no decision-relevant insight, need, or counterevidence and the main questions are covered. Repetition from one author/event does not establish saturation if important perspectives are absent. New consequential evidence can break the no-addition sequence with a recorded reason, but does not reset time or follow-up limits. Renaming directions, repartitioning batches, switching platforms, or reassigning workers cannot reset the sequence.

## At most two follow-up rounds per critical gap

Only follow up on gaps that could change a recommendation, rejection, deferral, condition, or important evidence strength. Record the claim, current support, decision impact, owner, method, and actual new result in existing notes/tasks. Each round must use a materially different source or verification method and fit the original collection allowance. Two is a ceiling, not a requirement.

A failed round still counts. New workers, wording changes, retries, or downstream review do not reset the same gap's counter. With no distinct method, stop immediately. At the second round, time limit, or collection stop, use existing evidence to qualify the conclusion, defer it, or mark it insufficient. Stage 8/9 cannot open a third round. Tool repair is separately bounded by [tool-readiness.md](tool-readiness.md), within the same clock.

## Save, resume, and stop

At every batch and before interruption/handoff, save all relevant acquired material, including unanalyzed items: traceable location, dates/metrics and observation time, read/unread extent, eligible/candidate/excluded status, same-origin relationships, actual search progress, gaps, timing, follow-up/saturation counts, stop reason, artifacts/version, and next step. Do not store credentials or unnecessary personal data.

A collection stop advances authorized work on saved evidence. Incomplete coverage does not block a bounded report and does not justify fabricated sources. Distinguish a completed delivery from completed original coverage using [completion.md](completion.md).

Explicit user pauses preserve the remaining budget and record the pause interval. Other interruptions do not automatically freeze the clock. If the deadline has passed, resume only to finish the minimal outstanding delivery from saved material; do not restart research or grant another delivery reserve. Reconstruct missing historical timing where possible; if unknown, record unknown and organize saved material rather than assigning a new budget.

If the user stops the whole task, stop immediately and return existing status/resumption location only. If authorization covers selected stages, do not cross that gate under the pretext of finishing delivery.

## Extensions and progress

Before requesting an extension, deliver usable existing work and state the extra time/cost, specific unanswered question, possible decision impact, and new deadline/reserve. Wait for explicit agreement. Silence, tool recovery, and general research permission do not extend the budget. Do not promise background work or indefinite waiting.

The main agent reports starts/ends, transitions, parallel work when applicable, blocks/stops, the delivery-reserve transition, and final delivery. State stage/name, actual operator, acquired findings, completion or limitation and why, and next step. Include elapsed/remaining time at budget checkpoints and follow any stricter host update frequency. Do not invent percentages or workers; progress does not add approval gates. Keep operational progress in chat/internal notes, outside the reader report.
