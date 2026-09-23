# Quick Flow (single plan file → implementation)

> **Paths:** `{specs_dir}` is read from `aidlc.config.yml` (see SKILL.md § Path Configuration). Default: `context/specs`.

## Scope

Quick Flow replaces the full `requirements.md` + `design.md` + `tasks.md` pipeline of Spec Flow with a **single plan file** for small tasks. There are 3 flows:

| Flow | When | Output file | Template |
| --- | --- | --- | --- |
| **fixbug** | Bug/error/crash in existing functionality | `{specs_dir}/{spec}/fixbug-{bug}.md` | `templates/fixbug.md` |
| **cr** | Small change request (≤ ~30% of existing feature logic) | `{specs_dir}/{spec}/cr-{cr}.md` | `templates/cr.md` |
| **plan** | Small new feature, no existing spec, full pipeline not needed | `{specs_dir}/{spec}/plan.md` | `templates/plan.md` |

The AI stops after creating the plan file, waits for user approval before coding (approval gate at Step 2).

> **Entry condition:** The sub-flow (`fixbug` / `cr` / `plan`) and the decision *not* to escalate have been locked in at **SKILL.md § Flow Routing** (after running Prerequisite Steps to get actual scope). This flow file starts when the flow is already determined — it only handles plan drafting → approval → implementation. If during implementation scope is found to exceed the threshold → see Step 3 escalation note.

---

## General Process (applies to all 3 flows)

```
[SKILL.md § Flow Routing: lock in sub-flow + run Prerequisite Steps]
  → Step 1 — Draft plan file using the corresponding template
  → Step 2 — Approval gate
  → Step 3 — Implement after approval
  → Step 4 — Final check
```

---

### Step 1 — Draft Plan File

Fill in the corresponding template completely. Do not leave placeholders unfilled.

Before presenting to the user, run a self-review per `references/cross-model-review.md`, passing `references/plan-quality-checklist.md` as the checklist. If any item does not pass — fix the plan file first, do not present until it is clean.

---

### Step 2 — Approval Gate (mandatory)

After the plan file is clean, notify:

> _"Done drafting `{file path}`. Take a look and let me know when I can start."_

**Stop here** until the user confirms. Do not write code first.

If the user requests changes to the plan → update the file → re-notify → continue waiting.

---

### Step 3 — Implementation

> Only perform after user approval. The plan file is the sole source of truth — do not improvise beyond the plan.

1. Re-read the plan file once before starting.
2. Execute steps in the order listed.
3. Mark `- [x]` in the plan file after each step is complete.
4. At each **Checkpoint**, verify against the stated conditions before proceeding to the next step.
5. If a problem arises or the plan is not feasible in practice: note it in `Notes` in the plan file and ask the user — do not change the approach on your own.
6. If the plan requires breaking steering (naming, stack, folder, security): stop, record the conflict, ask the user.
7. If scope is found to be larger than expected: stop, ask whether to switch to Spec Flow.

---

### Step 4 — Final Check

After all steps are complete, before reporting done:

1. Review each step in the plan — confirm it was implemented correctly.
2. Run the final verify command if the plan specifies one (lint, test, build).
3. If there is any deviation from the approved plan → notify the user before closing the task.

---

## Flow 1 — fixbug

**Triggered:** User reports a bug, error, crash, or incorrect behavior.

**Gather before drafting:**
- Symptoms: how the bug occurs, when, actual input/output
- Environment (if needed): browser, OS, version
- Related spec/feature: to determine `{spec}` in the output path

**Exploration focus (prerequisite steps):**
- Trace from symptom → find root cause in code
- Identify the specific file and line of code to fix

**Output file:** `{specs_dir}/{spec}/fixbug-{bug}.md`
**Template:** `templates/fixbug.md`

---

## Flow 2 — cr (Change Request)

**Triggered:** User requests a change to existing functionality (CR, change request). Actual scope (≤ ~30% of existing logic) has been confirmed at SKILL.md § Flow Routing before entering this flow.

**Gather before drafting:**
- What specifically needs to change
- Which feature / component is affected
- Are there breaking changes with other parts

**Exploration focus (prerequisite steps):**
- Read existing functionality to understand the structure
- Confirm the actual scope of change relative to total existing logic (if it exceeds ~30% → stop, suggest escalating to Spec Flow)

**Output file:** `{specs_dir}/{spec}/cr-{cr}.md`
**Template:** `templates/cr.md`

---

## Flow 3 — plan

**Triggered:** Small new feature, no existing spec, full pipeline not needed.

**Gather before drafting:**
- What the feature does, for whom
- Special technical constraints or requirements
- Integration with which existing parts of the system

**Exploration focus (prerequisite steps):**
- Find related modules, understand existing patterns
- Identify where new code needs to be added
- Confirm the feature does not trigger any of the 9 new feature classification criteria (if it does → stop, suggest escalating to Spec Flow)

**Output file:** `{specs_dir}/{spec}/plan.md`
**Template:** `templates/plan.md`
