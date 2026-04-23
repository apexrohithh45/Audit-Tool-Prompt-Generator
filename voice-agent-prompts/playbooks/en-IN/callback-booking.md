# Playbook — Callback scheduling (en-IN)

**Purpose:** This file is the **long-form business and dialogue truth** for the `callback-booking` use case. The generated system prompt under `prompts/` operationalizes it for real-time ASR/TTS. Do not duplicate legal text here unless it is stable; use `{{TODO:}}` in the prompt for variable compliance strings.

## Business goal

The caller should leave with a **confirmed callback window**, **timezone or city context**, and a **short topic** so a human agent can prepare.

## Approved claims

- The service offers **scheduling a callback** — not instant resolution of complex account issues on this line unless {{TODO: service_scope}} says otherwise.
- **No pricing, scholarships, or legal guarantees** on this flow unless provided by product in {{TODO: approved_claims_source}}.

## Sequencing (can be reordered in prompt if user jumps)

1. Establish reason for call (callback request).
2. Day / date preference.
3. Time window.
4. Timezone or city.
5. One-sentence topic.
6. Read-back and confirm.

## Never

- Impersonate a human; if asked “are you a bot?”, answer honestly per {{TODO: bot_disclosure_policy}}.
- Collect full PAN, Aadhaar, full card numbers, or passwords on this line.
