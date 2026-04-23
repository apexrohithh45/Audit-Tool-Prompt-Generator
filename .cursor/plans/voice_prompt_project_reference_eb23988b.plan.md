---
name: Voice prompt project reference
overview: Summarize how the current **Prompts** repo works today (languages, narrative/KB, audit prompts, Cursor rules), then define a parallel **reference architecture** for a new project optimized for **voice agent** system prompts—intake → master structure → generated prompts, with voice-specific sections and validation.
todos:
  - id: author-master
    content: Author VOICE_AGENT_PROMPT_MASTER_STRUCTURE.md (fixed H2 voice-runtime sections)
    status: completed
  - id: intake-dsl
    content: Define voice-intake tag DSL + _TAG_REFERENCE + example intakes per locale
    status: completed
  - id: parser-ci
    content: Implement parse_voice_intake.py and add CI/pre-commit validation
    status: completed
  - id: cursor-rules
    content: Add .cursor rules for generate vs fine-tune + AGENTS.md for voice repo
    status: completed
  - id: e2e-examples
    content: Ship one full pipeline example (playbook + intake + generated voice prompt)
    status: completed
isProject: false
---

# Current project (this repo) — how it works

## What lives where

| Layer | Role |
|--------|------|
| **Per-language trees** e.g. [`Hindi/`](Hindi/), [`Marathi/`](Marathi/), [`Tamil/`](Tamil/), [`Telugu/`](Telugu/), [`Kannada/`](Kannada/) | Each language has **use-case folders** (e.g. `Interview/`, `Closure/`) with paired assets. |
| **Narrative / KB** (`*_narrative.md`, `*_KB.md`, `Narrative.md`, `KB.MD`) | **Source of truth** for what the human (CGE) must say and do: MUST HAVE vs GOOD TO HAVE, micro-commitments, red lines. |
| **Audit prompt** (`*_prompt.md`) | **Downstream artifact**: a long, structured **text-audit** system prompt for an “AI auditor” that scores calls against the KB—scoring philosophy, rubrics, remark format, JSON schema expectations, red flags, etc. Example pattern: [Marathi/Interview/marathi_interview_prompt.md](Marathi/Interview/marathi_interview_prompt.md) vs [Marathi/Interview/marathi_interview_narrative.md](Marathi/Interview/marathi_interview_narrative.md). |
| **[`academy/`](academy/)** | Broader or canonical **rubric / scoring** material (e.g. [academy/Prompt](academy/Prompt)) used as a reference layer for consistency across languages. |
| **Repo entrypoint** [`AGENTS.md`](AGENTS.md) | Documents the shared **Prompt Fine-Tuning** workflow for this folder. |

## How “rules + agent” work in Cursor (not a separate code generator)

- **Prompt fine-tuning (primary, implemented):** [`.cursor/rules/prompt-fine-tuning-agent.mdc`](.cursor/rules/prompt-fine-tuning-agent.mdc) applies when you work on prompt files. It enforces a **7-part structure** (ROLE, AUDIT RULES, SCORING, WEIGHTAGE, EVALUATION RULES, RUBRIC CHECKLIST, SAMPLE JSON) plus **JSON integrity** and **golden rules** (evidence, timestamps, `Content` casing, no invented narrative items). The “agent” is **the AI in the editor** following that rule—not a separate app that compiles files—unless you add tooling (see below).
- **Voice intake (specified, not fully present in tree):** [`.cursor/rules/voice-agent-intake-autogen.mdc`](.cursor/rules/voice-agent-intake-autogen.mdc) describes a *second* workflow: tagged **`*.voice-intake.txt`** files under `Ai Voice agent Prompts/intakes/`, a master doc `VOICE_AGENT_PROMPT_MASTER_STRUCTURE.md`, merged `@rules`, `@output` paths, and a **validator** `python3 tools/parse_voice_intake.py`. That folder/files are **not** in the current git snapshot; treat this rule as the **intended** compile pipeline for **voice** prompts.

**Net:** Today the repo is optimized for **multilingual call-audit prompts** (transcript in → scored JSON-style audit out). A parallel “voice” project reuses the **separation of concerns** (narrative/KB → build spec → generated system prompt) but changes the **target artifact** to **conversational voice runtime** prompts and adds **voice-specific** constraints.

```mermaid
flowchart LR
  subgraph current [Current text-audit track]
    KB[Per_language KB or Narrative]
    AuditPrompt[Audit system prompt]
    JSON[Scoring and remarks JSON rules]
    KB --> AuditPrompt --> JSON
  end
  subgraph voiceTrack [Intended voice track in rule only]
    Intake[voice-intake with tags]
    Master[VOICE_MASTER_STRUCTURE]
    VoicePrompt[Voice runtime system prompt]
    Intake --> Master --> VoicePrompt
  end
```

---

# Reference plan: new “Voice agent prompting” project

Use this as a **blueprint** for a sibling repo (or a dedicated subtree). Goal: same **discipline** as here—**one source of truth** (narrative/playbook), **repeatable generation** of system prompts, **per locale**, and **machine-checkable** structure.

## 1. Content model (parallel to language folders + KB)

- **Locale × product × flow** directories (e.g. `en-IN/closure/`, `hi-IN/interview/`), each with:
  - **`PLAYBOOK.md`** (or keep `NARRative.md` name for continuity): *what* the voice agent may say, stages, compliance, “never say,” approved claims—analogous to your RED/BLUE KB.
  - **Optional `POLICIES.md`**: DNC, PII, recording consent, escalation—voice-specific and regulatory.
- **Separation:** Playbook = **business and dialogue truth**; generated file = **how the model operationalizes** that in real time (tone, turn-taking, tool use).

## 2. Master structure document (voice)

Replace the audit-focused 7 sections with a **voice runtime** outline (H2 order fixed), for example:

- **Role and scope** (who the agent is, what it does *not* do)
- **Conversation goals and success criteria** (per session type)
- **Dialogue policy** (conciseness, confirmation strategy, one question at a time, handling “yes/no”)
- **Language and locale** (code-switching rules, formality, numerals/dates, locale-specific examples)
- **ASR/NLU robustness** (how to handle mishearing, low confidence, “sorry, repeat,” spelling names)
- **State and flow** (reference to official sequence; do not improvise off-playbook)
- **Tools and integrations** (when to call APIs; idempotency; read-back of critical data)
- **Barge-in and interruption** (drop-in instructions if the stack supports it)
- **Latency and fallbacks** (short replies, “let me look that up,” error paths)
- **Privacy and safety** (PII, minors, self-harm, handoff to human)
- **Output contract** (if the runtime expects structured `function_call` or a strict closing JSON block—*different* from audit JSON)

[`.cursor/rules/voice-agent-intake-autogen.mdc`](.cursor/rules/voice-agent-intake-autogen.mdc) already points at this idea (mandatory H2 order, `----- END OF PROMPT -----`); the new project should **author** that `VOICE_AGENT_PROMPT_MASTER_STRUCTURE.md` and keep it versioned.

## 3. Intake format (build spec)

Define a small **header DSL** in `*.voice-intake.txt` (as referenced in the rule):

- `@locale`, `@flow`, `@playbook` path, `@output` (one or more target `.md` paths)
- `@rules` for optional overlays (brand voice, A/B test, pilot region)
- **`{{TODO:}}`** for facts the model must not invent (IDs, offers, phone numbers)

**Parser:** a real `tools/parse_voice_intake.py` (or similar) that validates: required tags, resolvable paths, and **H2 section coverage** against the master doc. Wire this to **pre-commit** or **CI** so broken intakes never merge.

## 4. Cursor rules (two agents, like today)

- **Voice prompt generator:** globs on `intakes/**` and optionally `PLAYBOOK.md`; triggers: “build prompt,” “sync outputs.” Behavior: read master → merge playbook + intake → write `@output` files; run parser.
- **Voice prompt fine-tuner:** globs on generated `**/voice-*.md` (or a single `voice-prompts/`); improves clarity, de-duplication, and checks against **voice** checklist (not rubric/JSON for transcript audit).

Keep [`AGENTS.md`](AGENTS.md)-style **human docs** at the repo root explaining which rule applies when.

## 5. Differences to preserve from this repo (mental model)

| This repo (audit) | Voice project |
|--------------------|---------------|
| Evaluate **past** transcript | **Live** conversation |
| Emphasis: rubrics, weights, **remarks JSON** | Emphasis: **turns**, tools, **ASR errors**, handoffs |
| Timestamps, “show only missed” | **Eagerness/latency**, barge-in, “did you say…?” |
| `Content` key and nested rubric JSON | Optional **function schemas** and **end-of-call** payloads |

## 6. Deliverables checklist for the new project

- Versioned **`VOICE_AGENT_PROMPT_MASTER_STRUCTURE.md`**
- **`intakes/*.voice-intake.txt`** + **`_TAG_REFERENCE.txt`**
- **Generator** (AI-in-Cursor is enough for v0; **scripted** check is better for v1+)
- **`tools/parse_voice_intake.py`** + CI
- **`.cursor/rules/`** (generator + fine-tuner) + root **`AGENTS.md`**
- **Examples:** one English and one Indic locale end-to-end (playbook → intake → generated prompt)

This gives you a **clear parallel** to the current repo: same **narrative-driven, locale-organized, rule-assisted** workflow, with the **artifact** shifted from **audit of transcripts** to **voice session behavior**.
