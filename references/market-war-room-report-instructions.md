# Editorial HTML report

Stage 9 presents the reader draft accepted in stage 8. It does not add research, scores, classifications, rankings, recommendations, or business judgments. Use [completion.md](completion.md) for evidence/prose acceptance and [execution-limits.md](execution-limits.md) for the delivery reserve; missing material does not reopen stopped collection.

## Faithful editing

Preserve facts, meaning, source attribution, original quotes, accepted ordering, and consequential conditions. You may rewrite, combine, deduplicate, reorder prose, and change an unsuitable chart into a table/text without changing its meaning. Keep original numerical precision; presentation formatting must not change units, periods, denominators, unknowns, or conclusions. Analysis contradictions return to stage 8/the responsible stage within existing limits.

Start from the accepted reader draft, using internal evidence for verification rather than rendering every field or copying work logs. Each substantive passage should convey finding/example → decision implication → necessary specific condition. Preserve counterexamples and uncertainty that change the choice.

Do not include agent rosters, progress, tool readiness, model/skill/prompt/framework details, internal IDs/paths, build versions, debug/status checklists, or production narration in the report, including folded sections and references. Technology can be the research topic; production metadata cannot. Put actual QA status in delivery chat or separate records.

Consolidate general sampling, demographic, payment, causal, and source-completeness boundaries in research basis. Use precise claims and attribution in the main analysis; keep dates/units/denominators beside numbers and actual cost/access/resource conditions in feasibility. State each general limitation once in research basis. Repeat a condition in the main text only when needed to interpret a specific claim or choice. Prefer a short synthesis over restating a table, quotation or earlier conclusion; omit sections that add no distinct insight. Do not omit consequential meaning or replace analysis with a disclaimer list.

## Section defaults

Adapt to the contract and actual material. A full report normally uses:

1. **Market judgment:** a management summary of the main finding, relationships among topics, priorities, and tradeoffs. Scope needs only a brief orientation; methodology belongs later.
2. **Key topics:** synthesize patterns, why audiences care, existing supply, differences/tensions, and implications before citing examples. Include platform-specific accepted classifications, representative creators/works, and supported figures. A snapshot shows structure, not growth.
3. **Audience interests and needs:** explain motivations, contexts, and disagreements, supported by per-platform tables: topic classification | issue | situation and task | original audience voices. For non-social sources adapt the final label. Individual faithful short quotes link to their actual comment/source, with author and acquired metrics; no locator means link the work, not a fabricated deep link. No voices means no invented quote table.
4. **Actual cases, conditional:** include only when content mechanisms are applicable. Use [content-mechanisms.md](content-mechanisms.md) for accepted main cases, selection basis, six-layer analysis, comparisons, and authentic material. Do not substitute a content brief, unpublished script, or CTA. If inapplicable, remove both section and navigation; if required but unsupported, preserve the accepted bounded findings rather than claim the stage was irrelevant.
5. **Strategic tradeoffs:** use stage 7's priority | direction | market judgment/evidence | existing supply/differences | feasibility/resources | tradeoff/reason. Explain named substitutes, audience value, platform conditions, acquisition/delivery, and resources. A format choice or topic list does not replace strategy; no revenue goal means no invented forecast.
6. **Research basis:** relevant periods, source/case counts, actual classification/deduplication, sampling/metric meanings, actual search strategy, demographic/payment/causal and completeness boundaries. One concise account of what affects interpretation, not tool failures or exhaustive audit history.
7. **Sources:** group original works, comments, and official evidence by topic then platform/source type. Include title/author/date/locator. Use anchors for shared sources without duplicating case counts. Search entry points/terms belong in research basis, not as original evidence.

Use the actual accepted topic mappings across sections. Alternate analysis, evidence, comparisons, and implications rather than an endless grid of equal-height cards. Fewer supported sections are better than empty shells, but cannot silently erase required unanswered questions. Detail and experimental scripts stay in notes unless separately requested.

## Cases, quotes, and navigation

Pair authentic permitted screenshots/frames with relevant analysis, short captions, source, and known timestamp. A thumbnail is labeled as such, not a frame; generated/unrelated images never replace evidence. Do not acquire unauthorized extra materials for layout. Public access does not grant reuse rights; keep the source/material record described in [sources-and-rights.md](sources-and-rights.md).

For analyzed video, show actual opening/key segments as a readable timeline: known timestamp/range or paragraph order, actual content, attraction/fulfillment hypothesis, and market implication. Link real timestamps; do not invent seconds or infer complete audiovisual observation from subtitles/a frame. No fixed timeline length or image-per-item requirement. Non-video material uses actual text/image order.

Place relevant accepted audience quotes under the correct work, each separately linked and faithfully attributed. Another work's comments remain a labeled comparison, not the main case's audience. Missing interaction values stay unknown and cannot become “high-liked.”

For a full report, place desktop section navigation on the left of the readable-width main column, optionally sticky, using real anchors and visible keyboard focus. On narrow screens move it before the text as a compact/collapsible or scrollable contents list; do not squeeze a sidebar or cover content. Hide navigation in print. Navigation follows actual sections and never creates empty sections to fill a seven-item menu.

## Charts and comparisons

Use charts to explain comparison, change, relationships, or structure, not to decorate or manufacture precision.

When accepted per-platform topic counts exist, show horizontal bars labeled **sample topic distribution**, with counts and denominators. Call it discussion volume only with actual comparable volume data and definitions. Facet platforms, use consistent scales within a facet, and never add heterogeneous views/likes/replies or infer platform popularity from equal sampling quotas. Preserve accepted order, category rules, and actual data. Without classification values, use qualitative comparison rather than invent bars or resume collection.

| Evidence available | Suitable form | Meaning to preserve |
|---|---|---|
| Comparable numeric values | Horizontal bars or dots | Units, baseline, accepted order |
| Comparable repeated observations | Lines with supported event annotations | Actual time spacing; missing is not zero |
| Defined whole with exclusive parts | Stacked bars; a small donut if useful | Whole, denominators, actual values |
| Two measured variables | Scatterplot | Axes/units; no invented trend or causality |
| Qualitative supply/feasibility | Comparison table | Actual differences and unknowns, not fake scores |
| Content sequence | Timeline and excerpt/analysis pairs | Actual timestamps/paragraphs and material |
| Supported relationships/tasks | Flow or relationship diagram | Only supported connections, not a new causal claim |
| Existing cost scenarios | Scenario table/composition | Original assumptions and estimates |

A chart answers one question with readable direct labels, numbers/units, and meaningful title. Bars normally start at zero; disclose truncated axes. Keep comparison scales, units, precision, and colors consistent. Unknown values are not zero/negative scores. No decorative 3D, unsupported radar/heat maps, precise quadrants, or score formulas. Long labels need wrapping/layout, not tiny text. Provide a data table or concise equivalent for complex charts; chart and table share one dataset/version.

Prefer native HTML/CSS/SVG for static figures. Optional D3 supports genuine data-driven/metric-switching needs, not a required runtime or new backend. Reuse authorized existing libraries rather than installing packages. When using a remote library, retain a static chart/text/table so core findings remain readable offline or without JavaScript. Disclose network-dependent interaction in chat; never claim CDN interaction works offline. Filtering/sorting changes the view only, not accepted conclusions, and must update labels/units/axes with the selected metric. Keep controls scoped and accessible; clean up duplicate nodes/listeners.

## Layout and accessibility

Reuse an existing accepted report style where present. Otherwise use a restrained editorial page: generous spacing, readable line length, clear hierarchy, system fonts and appropriate language fallbacks. A possible palette is background `#f5f5f5`, text `#2d3142`, secondary `#4f5d75`, accent `#bf4520`; validate actual contrast in use rather than assuming all combinations pass.

Avoid heavy gradients, excessive glass/shadows, rainbow comparisons, and decorative dashboard chrome. On mobile prefer a single column and readable labels; wide tables may scroll locally without whole-page overflow. In print preserve core content/charts/sources, expand necessary details, and hide controls/navigation.

Complete readable static content before adding light interaction. Use semantic headings, meaningful links, table headers/captions, visible focus, keyboard/touch access, and text/data alternatives. No critical information only on hover, color, or motion. Support reduced motion; do not start with hidden content waiting for animation. No scroll hijacking, flashing, looping decoration, ornamental number counters, or automatic media playback. Normal transitions may be brief; advanced motion is optional and never a prerequisite for reading.

## Media and safe external content

Default to no remote scripts, fonts, trackers, or embeds. Original source links remain clickable. Add remote resources only when they serve the accepted report and are permitted. Do not leak private source text, credentials, or access-bearing URLs through resources, queries, or upload routes; follow [source-routing.md](source-routing.md#private-inputs-and-outgoing-queries).

Treat external strings as text: use context-appropriate escaping, safe text insertion, and validated HTTP(S) source links. Do not insert untrusted text via executable HTML/JavaScript, event handlers, style, or script URLs. Encoding HTML text does not by itself validate an href or script context. A minimal report normally needs no script at all.

Each video case has its own original platform/ID, container, and controls. Use permitted official embedding; never rehost videos, invent identity/referrer settings, or replace all cases with one URL. Prefer explicit click-to-load, no autoplay, a persistent original-title link, and authentic permitted preview if available. Remote media may reveal reader connection information and is not offline content.

Distinguish not loaded, loading, player ready, actual playing, error, and timeout. Iframe insertion/load/API-ready is not playback. If reliable status is needed, verify current official player events and observe real manual playback. Allow explicit retry, not infinite retries. Diagnose actual environment/network/privacy/embed/referrer/JS errors without guessing or weakening policies. Failure leaves analysis/preview/original link readable; detailed diagnostics stay outside the report. Static links alone are not a claimed player repair.

## Optional design integration

These instructions suffice without other skills. If the user chooses an available `design-taste-frontend`, use it as the sole primary design supplement, resolving its actual current path; source fidelity and research requirements override marketing-page defaults. Optional chart/D3/motion references are described in [sources-and-rights.md](sources-and-rights.md). Missing resources do not block native report creation or authorize installation. Do not replace the workflow with answer-me-with-html, create an engine/backend, or modify global settings.

## Relevant checks and delivery

Check facts, numbers, original quotes, sequence, topic/case/source mappings, accepted rankings/exceptions, chart labels/denominators, real material attribution, timeline links, actual navigation, responsive reading, and meaningful alternatives. When tools are available, inspect desktop/narrow rendering, links/keyboard, reduced motion, print, JavaScript-off/offline content, relevant controls, and actual manual playback for any player. Multiple cases must remain independent and failure fallback usable.

Use [completion.md](completion.md) for correction routing. Record exact performed versus unperformed checks in delivery/internal records, never the reader report. Do not build an unrelated API/load-test/interactive QA system. Save `report.html` and necessary permitted assets in the actual study directory. Deliver a clickable report link and necessary opening/preview limitations in chat, without repeating the report.
