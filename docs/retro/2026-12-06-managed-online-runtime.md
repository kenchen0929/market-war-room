# Task retrospective — Managed online research

Internal development record; not part of a reader-facing research report. Machine-specific execution receipts remain in ignored local maintenance storage.

- Date (Asia/Taipei): 2026-12-06
- Project: market-war-room
- Task: implement the approved single-install managed public-source provider.

## 1. Challenge

The canonical source was identified as Panniantong/Agent-Reach, separate from the role library; the earlier reference-only draft is superseded by this implementation. The earlier instruction-only package depended on host research tools or supplied material. Linking another skill would leave users managing two installations. Upstream's complete setup/account/CLI surface also exceeded the desired initial public-source scope. A real removal trial exposed directory metadata being recreated during deletion; removal now retries that condition within a fixed bound and preserves ownership on failure. An isolated setup trial exposed an unsupported interpreter ABI and a missing HTTPS trust chain, despite a successful module import.

## 2. Resolution

Added a package-owned manager, pinned upstream source and hashed dependency resolution, a dedicated venv, and a narrow worker using selected public methods. The manager reuses a supported existing interpreter; the worker uses a locked CA bundle with certificate verification enabled. Readiness separates metadata, imports, public read probes and actual evidence sufficiency. The normal research rules remain authoritative after retrieval.

## 3. Decisions

- One Market War Room installation owns provider setup/update/disable/removal; no second skill or global package installation.
- First scope: public web search/read and anonymous GitHub repository search/read, with bounded issue/PR discussion reads. No account import or upstream CLI passthrough.
- Setup needs consent; ordinary authorized public queries reuse an enabled matching runtime. Private-input disclosure remains separately controlled.
- Updates use the reviewed manifest shipped with the skill. A candidate activates only after its import probe; failure preserves the prior active release. Integrity pins do not constitute a sandbox or dependency security certification.
- Retain upstream's exact MIT notice and installed dependency notices. Do not distribute a built venv as if all dependencies shared the project's MIT license.

## 4. Tools

Used existing Python/venv, urllib, subprocess, unittest and an available uv resolver. Network calls were limited to reviewed upstream/dependency retrieval and public test inputs. CI remains standard-library-only and offline; unit tests replace network/process calls with mocks.

## 5. Reusable case

- Generalizable: separate provider lifecycle, public-source adapters, disclosure consent and evidence acceptance.
- Suggested destination: a reviewed integration-development case or improvement to an existing skill, after normal de-identification.
- Project-specific source pins and public interfaces remain in this repository.

## 6. Evidence-backed learning suggestions

- A module import is insufficient for readiness: the isolated trial imported successfully but public HTTPS calls failed until the reviewed CA bundle was selected. See safe error classification in [the worker](../../scripts/reach_worker.py) and TLS/DNS regression cases in [worker tests](../../tests/test_reach_worker.py).
- Do not select a venv interpreter solely because the driver can run: the initial interpreter could not satisfy the binary-only lock. See the explicit installed-interpreter selection and regression in [lifecycle tests](../../tests/test_runtime.py).
- Preserve existing state across installer/probe failures and refuse unowned paths: lifecycle regressions cover bad archives, rejected candidate probes, diagnostic symlinks, operation locks and owned removal.
- Pre-commit review also identified that JSON escaping can expand a supported Unicode query beyond an 8 KiB protocol read. The worker now accepts the full declared query length within a bounded input envelope; regressions cover Chinese and supplementary-plane characters. Installation copies only the two runtime entry scripts; contributor tooling stays in the checkout. Review also found updates re-enabled a disabled runtime; update now preserves the prior state, with regressions for reused and rebuilt environments.

## 7. Follow-up

Broader platform support, authenticated channels, Windows runtime execution and independent security/legal review require separate scope and evidence. The exact manual verification receipts are retained locally rather than included in the reader-facing example.
