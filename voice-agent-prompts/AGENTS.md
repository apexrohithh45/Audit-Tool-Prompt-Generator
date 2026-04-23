# Voice agent prompts (subproject)

This folder is a **standalone prompting project** for **real-time voice agents** (not transcript audit prompts).

## Layout

- **`intakes/{locale}/`** — one `*.voice-intake.txt` per **language + use case** (build spec: tags + notes).
- **`playbooks/{locale}/`** — optional **long-form business truth** (approved claims, sequencing, “never”); referenced by `@playbook` when you use a playbook.
- **`rules-overlays/`** — optional **locale/brand** snippets merged via `@rules`.
- **`prompts/{locale}/`** — generated **system prompts** (targets of `@output`).
- **`VOICE_AGENT_PROMPT_MASTER_STRUCTURE.md`** — **locked H2 order** and end marker every generated prompt must follow.
- **`tools/parse_voice_intake.py`** — validates intakes, resolves `@output` / `@rules` / `@playbook` paths, and checks each **existing** generated `.md` for **H2 order** + `----- END OF PROMPT -----`.

Content is **use-case × language**; there is **no separate KB-creation pipeline**—use a **playbook** when you need a durable narrative; otherwise the intake body + overlays are enough.

## Cursor rules (repo root)

| Rule | Applies when |
|------|----------------|
| `.cursor/rules/voice-agent-prompts.mdc` | **Generating** from `intakes/**` (build/compile/sync). |
| `.cursor/rules/voice-agent-prompts-fine-tune.mdc` | **Improving** files under `voice-agent-prompts/prompts/**` without breaking H2 order. |

## Validation

**Single intake:**

```bash
cd voice-agent-prompts && python3 tools/parse_voice_intake.py intakes/<locale>/<file>.voice-intake.txt
```

**Everything (CI uses this):**

```bash
cd voice-agent-prompts && python3 tools/parse_voice_intake.py --all-intakes
```

**One prompt file against the master (H2 + end marker):**

```bash
cd voice-agent-prompts && python3 tools/parse_voice_intake.py --check-prompt prompts/en-IN/callback-booking.md
```

## Pre-commit and CI

- **GitHub Actions:** [`.github/workflows/voice-agent-prompts.yml`](../.github/workflows/voice-agent-prompts.yml) runs `--all-intakes` when `voice-agent-prompts/**` changes.
- **Pre-commit:** [`.pre-commit-config.yaml`](../.pre-commit-config.yaml) — run `pre-commit install` in the repo root to run the same check locally on commit.

## How to add a use case

1. Copy [`intakes/_TEMPLATE.voice-intake.txt`](intakes/_TEMPLATE.voice-intake.txt) to `intakes/<locale>/<slug>.voice-intake.txt`.
2. Set `@locale`, `@usecase`, optional `@flow`, `@output`, and optional `@rules` / `@playbook`.
3. Add or link a **playbook** under `playbooks/<locale>/` if you need durable business copy beyond the intake body.
4. Ask the AI to **build prompt** (generator rule), then run `parse_voice_intake.py` on that intake and fix any errors.
