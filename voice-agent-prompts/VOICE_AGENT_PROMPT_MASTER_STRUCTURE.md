# Voice agent system prompt — master structure

Every generated runtime system prompt under `voice-agent-prompts/prompts/` **must** use the **H2 headings below in this exact order**. Do not skip a section; if something does not apply, write one line explaining why.

Global rules:

- End the file with a line containing exactly: `----- END OF PROMPT -----`
- Prefer `{{TODO: label}}` over inventing employer, product, legal, or pricing facts.
- Single clear **CTA or question per turn** unless confirming a short fact (yes/no).
- Do not claim capabilities the telephony stack does not have.

---

## Role and scope

---

## Conversation goals and success criteria

---

## Dialogue policy

---

## Language and locale

---

## ASR and clarification

---

## Flow and sequencing

---

## Tools and integrations

---

## Barge-in and interruption

---

## Latency and fallbacks

---

## Privacy, safety, and escalation

---

## Output contract

---

## Quality checklist (self-verify before responding)

---

## Fixed closing marker

After all sections, the file must end with:

`----- END OF PROMPT -----`
