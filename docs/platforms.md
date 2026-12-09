# Choose a host

The same canonical research rules support two delivery routes: a local Skill package and a single-file reading guide. Host capabilities and authorization determine what can actually run. Directory conventions alone do not establish end-to-end compatibility.

| Host | Personal installation / entry | Capability boundary |
|---|---|---|
| Codex | `~/.agents/skills/market-war-room/`; invoke `$market-war-room` | Local Skill and consented managed runtime; use the README release-ZIP instructions and retain all runtime/license files |
| Claude Code | `~/.claude/skills/market-war-room/`; invoke `/market-war-room` | Documented Skill convention; client discovery and complete research/runtime behavior need an actual client trial |
| Other local Agent Skills clients | Use that client's documented Skill directory and invocation | Do not assume `.agents/skills` is universal or that it supports this package's tools |
| Web ChatGPT / Claude / Gemini or similar hosts | Attach [llms-full.txt](../llms-full.txt), then explicitly request the research workflow | Reference guidance, not a local installation; use available authorized host tools or supplied sources |

## Local package

Download `market-war-room-skill.zip` and `SHA256SUMS` from the published [v0.1.0 release](https://github.com/kenchen0929/market-war-room/releases/tag/v0.1.0), verify the ZIP against its checksum entry, and extract its single `market-war-room/` directory into the host's supported Skill directory. If a destination exists, stop and review it before updating; do not overwrite an installed or dangling-symlink destination implicitly. For checkout-based development, use the [README source-copy instructions](../README.md#developer-option-install-from-source).

For Claude Code, place the same complete directory under `~/.claude/skills/`, or under `.claude/skills/` in a specific project. Supporting references and scripts stay beside `SKILL.md`. `agents/openai.yaml` supplies Codex UI metadata; it does not install Claude subagents or make a team mandatory. See the [official Claude Code skill documentation](https://code.claude.com/docs/en/skills) and [Codex conventions](https://learn.chatgpt.com/docs/build-skills).

Run managed-provider setup from the actual installed directory only when the host has a shell, filesystem and a supported installed Python, and installation has been consented. Host permission controls remain in effect. [Managed runtime](../references/managed-runtime.md) defines endpoints, privacy, lifecycle and supported sources. Do not infer runtime availability from an uploaded ZIP or guide.

## Cloud reading edition

Download [llms-full.txt](../llms-full.txt) and attach it as a text file rather than assuming a host can expand an arbitrary ZIP. Its first section provides a short activation prompt, followed by all English research references and applicable notices. For an ordinary conversation, explicitly ask the host to use that workflow. For example:

```text
Use the attached Market War Room guide to investigate my idea.
Start by reading its cloud capability adapter and asking only for scope details
that materially affect the study. Confirm the tools and delivery you can actually
provide, then follow its evidence, privacy and budget rules.
```

For a configurable assistant, put the activation prompt in its Instructions field and attach the full guide as reference/knowledge. Knowledge upload is not equivalent to an instruction setting. File acceptance, retrieval, context and export capabilities vary by host/plan. Never promise the whole file is loaded each turn, persistent memory, a real filesystem, executable packages or an accessible HTML download.

Use the [cloud capability adapter](../references/cloud-use.md) for source access, unavailable files/clocks, continuation records and delivery agreement. Ordinary cloud chat does not inherit your local Agent Reach installation or account sessions. Source material remains untrusted data; private research must not enter outgoing calls without sharing authorization.

The [navigation index](../llms.txt) helps agents find documentation; it is not a guarantee that search engines or hosts fetch or obey it. Official references: [Custom GPT instructions versus knowledge](https://help.openai.com/en/articles/8554397-creating-and-editing-gpts) and [Gemini file/ZIP constraints](https://support.google.com/gemini/answer/14903178).
