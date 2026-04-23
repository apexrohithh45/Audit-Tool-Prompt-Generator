# Root Cause Analysis: Academy Call Effectiveness and Scoring

**Document type:** RCA with actionable items  
**Sources:** DA team report (Academy Sales BOB Call Analysis, 9 Mar 2026) + Prompt/rubric analysis (SCORING_ANALYSIS, scoring ideation, Impact sub-rubric)  
**Scope:** Academy Sales Telugu BOB calls; audit prompt, scoring, and process.

---

## 1. Problem Statement

- **Rubric scores are high and compressed:** Median normalized score is **91**; ~50% of leads have score >91; ~90% of leads fall in the **above-85** score bucket. Scores do not meaningfully separate average, good, and excellent calls.
- **Conversion does not improve with very high scores:** Conversion rate **increases** as score increases up to ~90, then **decreases** after crossing 90. Very high rubric scores do not correlate with higher conversions.
- **Section-level scores also compress:** In many sections, >90% of leads are in high-performing score buckets; trend lines (BoB % and conversion % by score bucket) are **almost flat**, so section rubrics do not differentiate outcomes.
- **Conclusion (DA):** Rubrics are either **too generous** when scoring, or they have **limited relation** to BoB / first-payment conversion. Rubrics may not be exhaustive for driving conversions.

---

## 2. Root Causes

### 2.1 Rubric design: default = perfect and high bar for “issue” (Prompt)

- The audit prompt sets **5.0 as the default** when no valid improvement or missed point is found; remarks are only for issues. The model must actively find something wrong to deduct.
- The bar for “issue” is high (missing point, wrong order, no acknowledgment, unclear without reiteration). “Minor tone variation” and a single valid acknowledgment (e.g. “Okay”) are explicitly not flagged.
- **Effect:** Partial or mediocre execution can still get 5.0 or high 4.x → score inflation and compression.

### 2.2 Averaging reduces discrimination (Prompt)

- Component score = average of several sub-components; section score = 0.7×must_have + 0.3×good_to_have; overall = average of 6 sections.
- **Effect:** Isolated weak spots do not pull the score down much; many calls cluster in the top band.

### 2.3 Rubric measures compliance, not conversion (Prompt + DA)

- The rubric answers: “Did CGE follow the official call narrative?” (coverage, order, acknowledgments). It does **not** measure student conviction, objection handling, or next-step commitment.
- **Effect:** High score = good script adherence, not necessarily effectiveness at BoB or conversion. DA finding that conversion drops after 90 is consistent with “compliance ≠ conversion.”

### 2.4 No impact / conviction dimension (Prompt)

- There is no sub-rubric that measures whether a section **landed** with the student (engagement, commitment language, clear next step). Conversion-critical sections (e.g. CCBP 4.0 Academy, DM Call Scheduling) are scored only on coverage.
- **Effect:** No way to correlate “impact” with BoB or conversion or to coach on persuasion quality.

### 2.5 One-sided feedback and no evidence (Prompt)

- Output emphasizes **what was missed** (remarks); “what was said” is not structured as evidence per component. When score is 5.0, remarks are empty.
- **Effect:** Hard to interpret scores and to validate deductions; coaching lacks transparency.

### 2.6 No calibration or segment-level validation (Process)

- DA recommendations: refine scoring for better separation and run **segment-based analysis** (e.g. by college tier, branch) to level the playing ground and see the direct effect of call performance on target metrics.
- **Effect:** Without calibration (human vs model) and segment-level analysis, we cannot confirm whether the issue is lenient scoring, rubric–outcome mismatch, or segment mix.

---

## 3. Actionable Items

### A. Prompt and rubric changes

| # | Action | Owner | Detail |
|---|--------|--------|--------|
| A1 | **Tighten definition of 5.0** | Prompt owner | Add explicit rule: 5.0 only when all must-have points are covered **clearly**, in order, with acknowledgment/reiteration where required, and no rushed or unclear delivery. If a point was only partially covered or understanding was not checked, cap at 4.5 for that component. |
| A2 | **Stricter acknowledgment for multi-point sections** | Prompt owner | After multi-point explanations (e.g. 3 call purpose points), one global “Okay” is not enough for 5.0 unless CGE paused after each point for a brief check. Otherwise score max 4.5 for that component. |
| A3 | **Flag rushed delivery** | Prompt owner | Add: “Rushed delivery (e.g. covering several points without pause) counts as an improvement point even if all points were mentioned.” |
| A4 | **Add Impact / Student Conviction sub-rubric** | Prompt owner | Pilot in **CCBP 4.0 Academy** and **DM Call Scheduling**. Score 1–5 on student conviction signals (commitment language, objection resolution, next-step clarity). Report impact score separately from compliance; do not blend into section score initially. Define what to look for (student verbal cues + optional CGE behaviors). |
| A5 | **Add evidence (“what was said”) per section/component** | Prompt owner | Require a short, timestamped evidence line per component (or per section): what CGE said and how student responded. Keeps remarks for “what was missed” but adds transparency and interpretability. |
| A6 | **Version and freeze rubric during experiments** | Process | Tag prompt/schema version when making A1–A5 changes; freeze one version for any A/B or segment analysis so results are comparable. |

### B. Process and analytics

| # | Action | Owner | Detail |
|---|--------|--------|--------|
| B1 | **Segment-based analysis** | DA / Analytics | Run analysis by user segment (e.g. college tier, branch, or other differentiators) to level the playing ground and measure the effect of rubric score (and, when available, impact score) on BoB % and conversion directly. |
| B2 | **Calibration study** | QA / Ops | Manually score a sample of 20–30 calls using the same rubric; compare human scores to model scores. If humans consistently score lower, treat as evidence of lenient rubric/model. |
| B3 | **Score–outcome dashboard** | DA | Maintain (or extend) dashboard: score distribution (overall and by section), BoB % and conversion % by score band, and—after A4—by impact score band. Track conversion curve (e.g. trend after 90) post–rubric changes. |
| B4 | **CGE-level variance** | DA / Ops | Analyze score distribution by CGE (e.g. top vs bottom quartile by average score) to see if the rubric discriminates between CGEs or compresses everyone high. |

### C. Coaching and operations

| # | Action | Owner | Detail |
|---|--------|--------|--------|
| C1 | **Coaching on impact (post A4)** | Sales / Training | Update playbooks to coach CGEs on impact in CCBP and DM sections: value articulation, objection handling, commitment and next-step clarity. Use impact score and evidence in feedback. |
| C2 | **Score interpretation guide** | Ops / Training | Publish a short guide for managers: what compliance score vs impact score means; why conversion can drop at very high scores; how to use evidence and remarks in coaching. |

### D. Governance

| # | Action | Owner | Detail |
|---|--------|--------|--------|
| D1 | **Revisit rubric after validation** | Prompt + DA | After A1–A5 and B1–B3: decide whether to expand impact to all sections, adjust weights, or add further conversion-oriented criteria based on correlation with BoB and conversion. |

---

## 4. DA Report Summary (for reference)

- **Report:** Academy Sales BOB Call Analysis – Report, 9 Mar 2026. Written by Sricharan Gunupati (DA, Sales Pod); Reviewed by Amal M Nair (Data Lead, Sales Pod).
- **Scope:** 1246 leads; Academy Sales Telugu BOB calls; calls >30 min, Analysis Status “Completed”; latest call per lead when multiple; scores normalized to 100.
- **Findings:** Median score 91; ~90% of leads in above-85 bucket; score proportional to BoB % above 80 but caveat that scores don’t truly differentiate BoB success; conversion % rises up to ~90 then decreases; >90% of leads in high score buckets at section level; trend lines almost flat → rubrics need revamping (too generous or weak relation to BoB/conversion).
- **DA Recommendations:** Redefine/refine scoring to create better separation between average, good, and excellent calls; run segment-based experiment (e.g. college tier, branch) to analyze effect of rubric score on target metrics.

---

## 5. Success Criteria

- **Score distribution:** Reduced compression; meaningful share of calls below top band (e.g. 4.7–5.0 or 90+ normalized).
- **Predictive validity:** Stronger monotonic relationship between score and conversion (or between impact score and conversion) where expected; no systematic drop in conversion at very high scores without explanation.
- **Operational:** Calibration shows acceptable human–model agreement; segment-level analysis in use for planning and coaching.

---

*This RCA should be updated when A1–A5 or B1–B4 are implemented and when new DA or calibration results are available.*
