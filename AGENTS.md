# Prompt Fine-Tuning Agent

This folder has **one shared agent** that applies to **every prompt file** here.

## How It Works

- **Rule:** `.cursor/rules/prompt-fine-tuning-agent.mdc`
- **When it applies:** Whenever you have a prompt file from this folder open (any file in the root or `*.md` under any subfolder).
- **What it does:** When you ask to **fine-tune**, **improve**, or **optimize** the prompt, the AI follows the Prompt Fine-Tuning Agent: it checks role clarity, scoring, evidence format, edge cases, output schema, and compliance rules, then suggests concrete edits and explains what changed.


## How to Use

1. Open the prompt file you want to improve.
2. Ask in natural language, for example:
   - *“Fine-tune this prompt.”*
   - *“Improve this prompt for clarity and consistency.”*
   - *“Make the scoring section less ambiguous.”*
   - *“Add a quick reference card at the top.”*
3. The AI will apply the fine-tuning dimensions (role, scoring, evidence format, edge cases, output, language rules, golden rules) and return concrete edits and a short summary.

No separate “agent per file” is required—the same agent runs for every prompt in this folder.

---

## Voice agent prompts (separate subproject)

For **real-time voice agent** system prompts (language × use case intakes, optional playbooks, no separate KB pipeline), see [`voice-agent-prompts/AGENTS.md`](voice-agent-prompts/AGENTS.md). Cursor rules: **generate** — `.cursor/rules/voice-agent-prompts.mdc`; **fine-tune** — `.cursor/rules/voice-agent-prompts-fine-tune.mdc`.
