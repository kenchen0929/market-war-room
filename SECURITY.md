# Security boundaries and reporting

Market War Room combines research instructions with a consented managed public-source runtime. It cannot enforce a sandbox, prevent every prompt injection, stop tools at a deadline, or certify source/report safety. Use your host's actual permissions and inspect sensitive actions.

The skill treats retrieved content as data, separates private inputs from outgoing queries, and defaults to reports without remote resources. The [source-routing](references/source-routing.md) and [HTML instructions](references/market-war-room-report-instructions.md) describe the operational boundaries. [Behavioral fixtures](evals/README.md) exercise particular failure modes; a pass applies only to the observed case/environment.

## Managed runtime

Setup downloads a commit-pinned, SHA-256-verified source archive and hash-locked dependencies into a dedicated venv. Only the manager's allowlisted web/GitHub search/read methods are exposed; no arbitrary upstream CLI, account setup, browser-session import or token forwarding is provided. The worker runs with a minimal environment, a fixed anonymous GitHub API client, HTTPS certificate verification and a locked CA bundle. Queries/URLs need `--public-input`, which is consent rather than automatic detection of private data. Exa/Jina/GitHub receive their respective public inputs and may retain them under their terms.

A venv and environment filtering are not a filesystem/network sandbox. Installed upstream/dependency Python code still executes with the user's process permissions. Hashes detect drift against packaged metadata, not hostile modification by the same local user, a malicious trusted release, or all vulnerable dependencies. The manager does not import accounts, but does not isolate the operating system from arbitrary malicious dependency code. Use a trusted package and host permissions. Source responses remain untrusted data; preserve prompt-injection and safe HTML boundaries after successful retrieval.

Disable prevents subsequent manager research commands; it does not revoke completed requests or stop another process already in flight. Updates activate only after the candidate import probe, not after proving all live endpoints. Removal is limited to the owned runtime directory, separate from research artifacts. Network/provider failure never authorizes TLS bypass, account repair, or another installation. See [the managed runtime guide](references/managed-runtime.md).

## Sensitive reports

Do not place live credentials, private research, personal data, signed URLs, or exploit targets in public issues. Use the repository's private vulnerability-reporting feature if enabled; verify its availability before sharing sensitive details. If no private channel is available, open a non-sensitive issue requesting a contact route and wait before sharing details. Do not invent or infer a maintainer email.

Provide the affected revision, environment, minimal sanitized/synthetic reproduction, observed tool/HTML behavior, impact, and any uncertainty. Ordinary validator/docs bugs can use the public bug template.

## Review scope

Deterministic checks cover package structure and limited unsafe patterns; they are not a comprehensive secret scanner, legal review, or skill-security audit. Formal independent security review must use a trusted workspace/session and satisfy its review tool's isolation requirements. No formal security certification or guaranteed response SLA is claimed.
