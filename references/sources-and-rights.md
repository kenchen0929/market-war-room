# Sources, rights, and optional resources

This package's [MIT license](../LICENSE) covers the project material offered by its maintainer. A citation is not permission to copy or redistribute third-party material. Do not infer rights from public accessibility, installed files, or this package's license. This record is provenance guidance, not a completed historical rights audit or legal determination.

## Package provenance

| Material | Origin and treatment |
|---|---|
| Research instructions | Adapted from the maintainer-supplied Market War Room skill. The public edition removes personal paths and mandatory private dependencies, separates team details, and consolidates/edits English references. No external role library is included. Historical authorship/rights have not been independently audited. |
| Offline example | Project-authored, explicitly synthetic workshop notes and analysis; not real interviews, vendor data, transactions, or market validation. The report is edited from the earlier local synthetic exercise. No third-party media is bundled. |
| Validator and regression checks | Project Python code using only the standard library. No copied third-party runtime code is bundled. |
| Managed source runtime | Market War Room-authored manager/worker; upstream source is fetched only after setup consent, from the exact commit/hash in [the manifest](../runtime/upstream.json). The full upstream MIT notice is retained in [third-party notices](../THIRD_PARTY_NOTICES.md) and copied into each managed release. Locked dependencies retain their own licenses. No upstream source archive, dependency wheel or built environment is committed to this package. |
| Skill packaging guidance | Uses the [official skill directory/metadata conventions](https://learn.chatgpt.com/docs/build-skills). This is a documentation reference, not a copied manual or an endorsement. |
| CI checkout | Invokes the official [actions/checkout v6.1.0 release](https://github.com/actions/checkout/releases/tag/v6.1.0), pinned to its inspected commit; no action source is bundled. The GitHub service fetches it only if an authorized repository later runs the workflow. |
| Pages deployment | The separate manually dispatched workflow pins official [configure-pages](https://github.com/actions/configure-pages), [upload-pages-artifact](https://github.com/actions/upload-pages-artifact) and [deploy-pages](https://github.com/actions/deploy-pages) commits. No action implementation is bundled; hosting does not grant rights in research material. |
| Google Trends interpretation | Links in [collection.md](collection.md) identify official interpretation sources; no Trends dataset is bundled. |

## Optional integrations

Resolve local integrations from the current Available Skills and the user's specified library. A display name does not uniquely identify a public upstream, installed version, license, tool access, or compatibility.

| Resource name | Identification and use |
|---|---|
| `call-agent-team`, compatible role library such as `agency-agents-zh` | User-provided local integration; no verified public distribution URL is designated here. Required only for explicitly selected team mode. Record actual source/version/license locally before use. |
| `design-taste-frontend` | Optional local design adapter. The maintainer identifies [Leonxlnx/taste-skill](https://github.com/leonxlnx/taste-skill) as a related upstream design resource. This does not assert that a local adapter is an unchanged upstream version. No upstream skill text/assets are bundled here. |
| `ui-ux-pro-max` | Optional locally resolved chart reference (`data/charts.csv`); no verified distribution/version is designated by this package. Do not assume any same-named repository is the installed source. |
| `build-backend-dashboard-website` | Optional local D3 reference (`references/d3-visualization.md`), not a required dashboard workflow. No public distribution is asserted. |
| `build-motion-website-experiences` | Optional local guidance for advanced page motion only; not installed by this package. |
| `agent-reach` | Upstream: [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach); [English documentation](https://github.com/Panniantong/Agent-Reach/blob/main/docs/README_en.md), [upstream MIT notice](https://github.com/Panniantong/Agent-Reach/blob/main/LICENSE). It is separate from the `agency-agents-zh` role library. The [managed provider](managed-runtime.md) uses a reviewed pinned subset after consent. A separately installed skill remains optional and explicitly invoked, with its own runtime/account rules; it is not overwritten. No upstream source archive or installed dependency is bundled in this repository. |

If an optional source is unavailable, default single-agent/native HTML work remains supported. Before copying or distributing any external code, roles, style assets, fonts, or libraries, inspect its actual source/version and required notices. If redistribution requires a notice, keep it; do not add a meaningless blanket NOTICE when nothing third-party is shipped. Reference access does not authorize installation or settings changes.

## Material record for a research report

Record only necessary information in the study's existing source notes:

| Source/material | Creator, original location, dates | Intended use | Basis for this use | Attribution and distribution limits |
|---|---|---|---|---|
| Synthetic example S1–S3 | Project-authored fictional workshop source notes dated 2026-12-01 | Offline teaching and comparison | Project-authored fictional text under this package's MIT notice | Keep synthetic status and attribution; do not present as real market evidence |
| Actual third-party item, if used | Record the real author/page/date and actual material span | Short quote, screenshot, linked preview, official embed, or other specific use | Record actual permission/license/platform condition or that it remains unresolved | Preserve required attribution/notices and audience/geography/distribution limits; unresolved reuse uses links/summary rather than copied assets |

Do not invent permission or rely on “source linked” as the basis for redistribution. Use only the necessary excerpt, distinguish original and translation, and avoid unnecessary personal data. Do not rehost videos or copy paid-course content. Signed/private URLs do not belong in public reports. Keep source/rights details needed for interpretation near the material; internal permission-check history belongs in notes.

## Generated-report FAQ

**Is every report MIT?** No. Separate the project's included instructions/layout/code, the user's supplied material, and third-party text/media. This package cannot grant rights to someone else's inputs or evidence. Preserve the applicable MIT notice when redistributing substantial project material and satisfy other rights independently.

**Can I use a report commercially?** Check the actual included materials and your permissions for the intended distribution. The package license does not clear third-party inputs, personal information, or platform conditions.

**Does using a link mean the report is offline?** Core analysis can be offline while source links/optional embeds require network access. An embed can expose reader connection information; default examples do not load third-party resources.
