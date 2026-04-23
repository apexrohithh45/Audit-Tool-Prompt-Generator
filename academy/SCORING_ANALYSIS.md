# Academy Audit: Why Scores Are High & How to Check Scoring vs Conversion (SR)

**Context:** Academy (CGE–student career guidance calls). Analysis showed right-skewed scores; after normalization median ≈ 91. Goal: understand if scoring is correct, why scores are high, and whether CGEs are actually good — and whether score correlates with lead → SR (seat reservation).

---

## 1. Why Scores Are Likely High (By Design)

The current rubric is built so that **the default is 5.0** unless the model finds a clear issue. Several design choices push scores upward.

### 1.1 Default = Perfect (5.0)

- The prompt says repeatedly: **"If no valid improvement or missed points → Score is 5.0"** and **"Do NOT add remarks when CGE followed narrative correctly."**
- So the auditor must **actively find** missing/wrong/out-of-order behavior to deduct. Anything ambiguous tends to stay 5.0.
- **Effect:** Unless something is clearly wrong, the model defaults to "followed narrative" → 5.0. That inflates scores.

### 1.2 Averaging Smooths Out Lows

- **Component level:** Must-Have score = **average** of all must-have component scores (e.g. Call Purpose, Do You Think Important, Understanding Background). One low component (e.g. 3.0) among 5.0s gives (5+5+3)/3 = 4.33.
- **Section level:** Section = **0.7 × must_have + 0.3 × good_to_have**. So Good-to-Have is only 30%; even a weak Good-to-Have (3.0) with strong Must-Have (5.0) gives 0.7×5 + 0.3×3 = 4.4.
- **Overall:** Overall = **average of 6 section scores**. To get overall < 4.0 you need several sections genuinely low. A few 5.0 sections keep the average high.
- **Effect:** You need multiple clear failures before the overall score drops. A few weak spots don’t pull the score down much.

### 1.3 Bar for "Issue" Is High

- Issues are: **missing** points, **wrong order**, **incomplete** delivery, **no acknowledgment when required**, **unclear student response without reiteration**.
- "When NOT to Flag" includes: *"Minor tone variation that doesn't affect message delivery"*, *"Student gave valid acknowledgment"* (e.g. "Okay", "Yes", "Ha") → no flag.
- So "partial" or "mediocre" execution (e.g. mentioned the point but didn’t check understanding, or rushed) can still be treated as "followed narrative" and get 5.0 or 4.5.
- **Effect:** Only clear, checklist-style failures get penalized. Quality of delivery (clarity, engagement, persuasion) is not explicitly scored, so scores stay high.

### 1.4 Rubric Measures Compliance, Not Conversion

- The rubric answers: **"Did CGE follow the official call narrative?"** (cover points, order, acknowledgments, reiteration).
- It does **not** answer: "Did the student understand?", "Was the student persuaded?", "Did the call lead to SR?"
- So **high score = good script adherence**, not necessarily good at converting. If the goal was to predict or correlate with SR, the rubric may be measuring the wrong thing for that purpose.

---

## 2. Is Scoring "Correct"?

Scoring is **internally consistent** with the prompt: 5.0 = followed narrative with no issues; below 5.0 requires remarks. So the **logic** is correct.

The open question is **validity**: does "followed narrative" match what you care about?

- If the goal is **"Are CGEs following the script?"** → scoring is aligned; high scores mean script compliance.
- If the goal is **"Does this call lead to SR?"** → scoring may be misaligned, because script compliance and conversion are different. You need to **check correlation** (see below).

---

## 3. Why Are Scores High? Three Possibilities


| Possibility                   | What it means                                                              | How to check                                                                                                                             |
| ----------------------------- | -------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| **A. Rubric is lenient**      | Bar for "issue" is low; many calls get 5.0 even when execution is average. | Calibrate: manually score 20–30 calls (same rubric). If human auditors give lower scores on the same transcripts, rubric/LLM is lenient. |
| **B. CGEs are actually good** | CGEs really do follow the narrative most of the time.                      | Compare score distribution by CGE tenure/cohort; check if new CGEs score lower. Also run calibration (A).                                |
| **C. Both**                   | Rubric is lenient *and* CGEs are decent.                                   | Do A and B; then check correlation with SR (Section 4).                                                                                  |


Recommended: run a **calibration study** (human vs model on same transcripts) and **segment by CGE** (e.g. top vs bottom quartile by average score) to see if score varies meaningfully.

---

## 4. Does Score Correlate With Conversion (SR)?

To know if the rubric is **useful for conversion**, you need:

1. **Score vs outcome:** For each call (or lead), you have audit score (or section scores) and outcome: **SR yes/no** (and ideally time to SR).
2. **Analysis:**
  - Correlation (or rank correlation) between score and SR rate.  
  - SR rate by score band (e.g. 4.5–5.0 vs 4.0–4.5 vs 3.5–4.0 vs <3.5).  
  - If possible: same by section (e.g. does "CCBP 4.0 Academy" or "DM Call Scheduling" section score predict SR better?).

**If score and SR are not correlated (or weakly correlated):**

- The rubric is measuring **compliance**, not **effectiveness** for conversion.
- Options:  
  - Add or emphasize dimensions that are likely to drive SR (e.g. clarity of value, handling objections, commitment/next step clarity, parent/DM scheduling), **or**  
  - Keep current rubric for compliance and build a **separate** "conversion quality" or "SR predictor" score (different criteria, possibly different model/labels).

**If score and SR are positively correlated:**

- High scores are at least somewhat meaningful for conversion.
- You can still tighten the rubric (see Section 5) to spread scores and better discriminate between CGEs.

---

## 5. Optional: Making the Rubric Less Lenient (Better Discrimination)

If you want scores to spread more and better reflect quality (and possibly SR), you can change the prompt in these ways **without** changing the narrative.

### 5.1 Tighten "Perfect" (5.0)

- Add an explicit rule: **"5.0 only when all must-have points were covered clearly, in order, with acknowledgment/reiteration where required, and no rushed or unclear delivery."**
- Add: **"If a point was only partially covered or the student’s understanding was not checked, score at most 4.5 for that component."**
- This reduces "default 5.0" when execution is merely okay.

### 5.2 Add a "Quality of Delivery" Criterion

- For key components (e.g. Call Purpose, Old vs New SD, Micro-commitment), add: **"Score 5.0 only if the point was explained clearly and CGE checked understanding (e.g. 'Ardham ayyinda?'). If the point was said but not checked, max 4.5."**
- This separates "mentioned" from "explained and verified."

### 5.3 Stricter Acknowledgment / Reiteration

- Current: "If student said Okay/Yes/Ha → Do NOT flag."  
- Option: **"After multi-point explanations (e.g. 3 call purpose points), one global 'Okay' is not enough for 5.0 unless CGE paused after each point for a brief check. Otherwise score 4.5 for that component."**
- Makes 5.0 require more deliberate verification.

### 5.4 Narrow "When NOT to Flag"

- Add: **"Rushed delivery (e.g. covering several points without pause) counts as an improvement point even if all points were mentioned."**
- So "covered but rushed" is no longer treated as perfect.

### 5.5 Recalibrate Bands (Optional)

- Keep 1.0–5.0 but make the bands stricter, e.g.:  
  - **5.0:** All points covered, order correct, acknowledgments/reiteration done, delivery clear.  
  - **4.0–4.9:** All points covered but 1–2 improvement areas (e.g. one missing ack, or rushed).  
  - **3.0–3.9:** One missed point or 3+ improvement areas.
- Then ensure the prompt’s examples and "Score-Remarks Consistency" match these definitions.

Implementing 5.1–5.4 in the Academy Prompt would likely **lower** the median score and increase spread, so you can better see which CGEs and which sections need improvement, and then re-run correlation with SR.

---

## 6. Summary


| Question                             | Short answer                                                                                                                                           |
| ------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Is scoring correct?**              | Yes, relative to the prompt (compliance with narrative). Validity for conversion is unknown until you run score vs SR.                                 |
| **Why are scores high?**             | Default is 5.0; averaging and a high bar for "issue" keep scores up; rubric does not penalize mediocre delivery.                                       |
| **Are CGEs actually good?**          | They may be; you need calibration (human vs model) and segmentation by CGE to tell.                                                                    |
| **Will score help conversion (SR)?** | Only if score correlates with SR; run the analysis in Section 4. If not, consider adding conversion-oriented criteria or a separate SR-focused metric. |


**Next steps:**

1. Run **score vs SR** (by call/lead and by score band; optionally by section).
2. Run a **calibration** (human score same transcripts with same rubric; compare to model).
3. If you want more discrimination, **tighten 5.0** and add delivery-quality rules (Section 5) and re-run; then check score–SR again.

