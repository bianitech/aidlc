# Cross-Model Quality Gate — Detailed Process

## 1. Gate Process (4 steps)

After completing a draft (steering file or spec artifact), before presenting it to the user for approval:

1. **Self-Review** — The drafting model re-reads its output against the checklist at `references/spec-quality-checklist.md` (spec artifact) or `references/steering-quality-checklist.md` (steering artifact).

2. **Cross-Model Review** — Paste the draft into a different AI model (or a new session) with the following prompt template:

   ```text
   You are a QA reviewer for an AIDLC artifact. Please review the following
   [artifact type] against the provided [steering/requirements/design].

   Check for:
   - Logical contradictions or conflicts
   - Missing edge cases or error paths
   - Terminology drift from the glossary
   - Over-engineering or under-specification
   - Boundary violations (feature content in steering, or project content in spec)
   - Traceability gaps (IDs not referenced, orphaned rules)

   Return a numbered list of issues with severity (BLOCKER / MAJOR / MINOR).
   If no issues are found, write "No issues detected."

   === ARTIFACT ===
   [paste draft]

   === REFERENCE ===
   [paste steering or upstream spec]
   ```

3. **Resolution** — Fix BLOCKER and MAJOR before presenting to the user. MINOR goes into `Open Questions` or is fixed inline.

4. **Disclosure** — When presenting the artifact to the user, briefly note:
   - Whether cross-model review was performed
   - Number of issues found and resolved
   - Which MINOR issues were moved to Open Questions

## 2. Suggested Model Pairing

| Drafting Model | Suggested Review Model | Advantage |
| --- | --- | --- |
| Claude | GPT-4o / Gemini | Different reasoning patterns catch different assumptions |
| GPT-4o | Claude / Gemini | Strong at checking logical consistency |
| Gemini | Claude / GPT-4o | Good at detecting over-engineering |
| Any model | Same model, new session | Eliminates context bias from the drafting session |

## 3. Lightweight Alternative (single-model)

If cross-model review is not feasible, use a **new session** of the same model with the review prompt above. This still eliminates context bias accumulated during the drafting process.
