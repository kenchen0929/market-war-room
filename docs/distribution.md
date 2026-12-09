# Distribution and publication

Canonical research rules remain in `SKILL.md` and `references/`. [The generator](../scripts/build_distribution.py) creates the root [navigation index](../llms.txt), [single-file guide](../llms-full.txt), install ZIP, checksums and Pages artifact without network access or dependencies beyond Python's standard library. Do not hand-edit generated reading files. Version 0.1.0 is defined once in the generator; the release-note filename/tag must match it.

## Build and check

```sh
python3 -B scripts/build_distribution.py
python3 -B scripts/build_distribution.py --check
python3 -B scripts/validate.py
python3 -B -m unittest discover -s tests -v
```

`dist/` is ignored. The build uses an explicit install/site allowlist and rejects escaping inputs and output symlinks. ZIP members have stable paths, timestamps, permissions and stored bytes. Identical committed input and metadata yield identical output bytes; there are no build timestamps. The ZIP contains only installation files and public build provenance, not upstream source downloads, venvs, caches, research, evaluations or retrospectives. Full local examples remain in the repository; the site gets only the standalone synthetic report.

The guide uses a content fingerprint for its canonical input files. It namespaces section anchors, resolves included reference links internally, and points other links to canonical repository pages. `agents/openai.yaml` is local-client UI metadata, not cloud behavioral guidance. Source/dependency Python code is not presented as instructions for an ordinary cloud chat. Read the [cloud adapter](../references/cloud-use.md) for capability boundaries.

## Published release

[v0.1.0](https://github.com/kenchen0929/market-war-room/releases/tag/v0.1.0) was published on 2026-12-09. Its tag and downloadable artifacts identify that released source. Documentation fixes on the default branch do not retroactively change those artifacts.

## Prepare a subsequent release

1. Choose a new version for any subsequent packaged release; update `VERSION` in the generator, add matching release notes, and update the changelog and installation links. Do not move or overwrite a published tag or its assets. Review a clean commit containing fresh generated files. Re-run the checks above. Review the exact public file list and third-party notices.
2. Build from that commit using `python3 -B scripts/build_distribution.py --release`. This refuses modified/untracked source files and stale guides. Inspect `dist/build-info.json` and the actual ZIP member list. Local previews from a modified tree are allowed without `--release`, but must not be published as the release.
3. Verify the GitHub account, destination `kenchen0929/market-war-room`, visibility and publication scope using the actual tool. The intended account is `kenchen0929`; stop on a mismatch. Follow the maintainer's per-push confirmation rule for branches and tags. Do not silently create a tag from an unreviewed default branch.
4. Under actual publication authorization, tag the reviewed commit with the chosen version and publish the assets with its matching release notes. See the [v0.1.0 notes](releases/v0.1.0.md) for the existing release. The source tag, `build-info.json` commit and packaged version must agree. Existing releases/tags are not overwritten automatically. Do not commit ZIPs or venvs into Git.
5. Read back the release/tag/assets and verify downloaded checksums. A local build is not a published release.

No release is created automatically on merge. CI checks freshness and builds artifacts without writes, installs or model calls. Publishing is an explicit maintainer action.

## About metadata

Suggested description:

> Evidence-based market research skill for AI agents, with managed public-source research and traceable HTML reports.

Initial topics: `agent-skills`, `codex`, `market-research`, `ai-agents`. Add `claude-code` only after an actual client trial. These labels improve discoverability; they do not guarantee search indexing or ranking.

Set Website to the confirmed Pages URL only after deployment succeeds. Expected project URL: `https://kenchen0929.github.io/market-war-room/`; do not describe it as live before observing it.

## GitHub Pages

[The Pages workflow](../.github/workflows/pages.yml) accepts explicit dispatch on `main` only, verifies package/tests/generated files, builds the allowlisted `dist/site`, then deploys that artifact. PRs and ordinary pushes do not deploy. The upload build has read-only repository access; only the deployment job receives `pages: write` and `id-token: write`. Official action commits are pinned and require review before updating.

After account/owner verification and deployment authorization, configure the repository's Pages source to GitHub Actions and restrict the `github-pages` environment to the default branch. Dispatch the reviewed workflow and read back its result. Verify the project URL, report, guide download, license links, project-subpath navigation and no unintended network resources. Do not deploy the repository root, entire `docs/` folder or `.market/`.

The hosted site helps direct reading and previewing, but is not a guarantee that a search engine or conversational AI retrieves, indexes or follows it. Research/source access still follows each host's policy.
