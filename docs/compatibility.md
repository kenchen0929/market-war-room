# Compatibility and observed validation

The project uses the Agent Skill folder conventions and is designed for Codex with local file access. Instructions are portable guidance, not a claim of tested support for every client/model/provider. Local checks do not establish publication status or compatibility with untested environments.

## Scope of records

| Surface | Status and evidence |
|---|---|
| Python package validator/unit suite | Python 3.10+ is the intended tooling floor. The offline validator and unit suite use only the standard library. |
| Isolated installation | The README shell block is checked with its destination redirected to a temporary directory, including a path with spaces and an existing destination. No global installation is changed. |
| Codex single-agent research | Offline synthetic scenarios are recorded separately from static checks. A scenario result applies only to its actual revision/host/tool conditions. |
| Browser | The optional browser checker covers desktop/mobile reading, navigation, offline content and selected accessibility behavior. Run it in the target environment; CSS presence alone is not rendering. |
| GitHub Actions | A read-only-permission offline-check workflow is configured. Check the hosted result for the relevant commit separately; local tests do not establish runner success. |
| Single-file and installation artifacts | Offline packaging checks cover namespaced reference links, retained notices, install ZIP contents, checksums, reproducibility and excluded private files. Uploading/reading the guide in a specific cloud product is a separate behavior check. |
| Claude Code | Personal/project paths and slash invocation follow official conventions. End-to-end discovery, research and managed-provider execution have not been established in that client. |
| Pages | An allowlisted site builder and manually dispatched workflow are provided. Local artifacts do not establish a deployed URL or provider indexing. |
| Windows/other clients/models | Not established by a passing macOS run. Manual copy instructions are provided; Windows shell behavior, native role loading and UI discovery need separate observations. |
| Managed public-source provider | Dedicated standard CPython 3.10–3.13 environment; web search/read and anonymous GitHub repository search/read with bounded issue/PR discussion. Setup/import and live provider access are separate checks; use the documented doctor commands. Other channels and authenticated accounts are not enabled. Windows runtime execution needs separate validation. |
| Live social sources, team integrations, embedded media | Availability varies. No general access/playback/team support is established by the offline example. |
| Formal independent security/rights review | Not completed. Behavioral fixtures and notice checks are narrower observations. |

See the [evaluation guide](../evals/README.md) for reproducible scenarios and [contributor checks](../CONTRIBUTING.md#checking-a-change) for package checks. Keep machine-specific execution logs in private maintenance records.
