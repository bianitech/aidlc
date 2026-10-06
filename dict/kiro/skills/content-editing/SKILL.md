---
name: content-editing
version: 1.0.0
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  Apply a set of editing and expression criteria when writing new content or
  revising existing documents (Markdown, reports, technical descriptions, long
  messages, specs, READMEs...). Focused on reader comprehension: the document
  must contain enough information for its purpose without being redundant or
  rambling, distinguishes fact/inference/recommendation, removes information
  that doesn't serve understanding-deciding-acting, preserves common technical
  terms, and includes a self-check checklist before finishing. Always use this
  skill when the user asks to: edit, rewrite, proofread, polish tone, improve
  phrasing, make something easier to understand, tighten content, polish a
  document/report, or when writing any long document (more than a few
  paragraphs) and wanting to ensure expression quality before it reaches the
  reader — even when the user just says short things like "edit this
  paragraph", "tighten this up", or "make this easier to read".
---

# content-editing

## Overview

This skill doesn't generate business content — it shapes **how existing content** (ideas, data, conclusions) is expressed so the reader understands correctly, quickly, and without having to decode it themselves.

Applies when:
- Writing a new document (report, spec, README, technical description, long message).
- Editing an existing document (rewrite, tighten, clarify, polish tone).

Underlying principle: **the goal of the output is to help the reader understand, decide, or act — not to prove the writer (or the AI) understood the problem.** Every expression decision below traces back to this principle.

---

## 1. Editing goals

- **The document must be complete for its purpose and scope.** Don't omit information the reader needs to understand the problem, make a decision, or take action — completeness isn't something to sacrifice for clarity.
- **Complete doesn't mean including everything possible.** Remove information that's irrelevant, duplicate, or redundant relative to the document's goal — that's what makes a document long-winded, not necessary information.
- **When content is already complete but poorly structured, making key information hard to find, fix the structure instead of cutting necessary information.** Don't shorten a document just to make it shorter; the goal is "sufficient and clear," not "as short as possible."
- **Only keep information that serves one of three purposes: understanding, deciding, or acting.** Information that fits none of these three should be cut — this is the criterion for removing redundancy, not a reason to cut necessary information.
- **Don't write to prove you understood the problem.** Don't repeat requirements, insights, or context just to make the output look complete — the reader already knows that part or doesn't need it to continue.
- **Length should match the complexity of the problem**, not the length of the input or the amount of information gathered. Simple problems get short answers; complex problems need more context and detail.

## 2. Presentation

- **Lead into the point — the goal is not going in circles, not skipping necessary context.** If the reader already has enough context, go straight to the main content. If the content depends on background, current state, the problem, or the goal, provide that information first — don't cut the lead-in just to shorten the content if omitting it would make the reader misunderstand or struggle to follow why what comes next matters. The lead-in should build context step by step, not open with filler, long background, or irrelevant information. Every step of the lead-in must earn its place: if removing a part still leaves the reader understanding what follows, cut it (see the suggested flow in section 3).
- **Progressive disclosure** — present information in order: core information → details necessary to understand/execute → additional detail → edge cases and exceptions. Wherever the reader stops, they've already got the most important part.
- **One idea per unit.** Each paragraph focuses on one main idea; each section answers one question or solves one problem.
- **Use structure when it helps information get found and understood faster**: headings, bullets, numbered lists, tables, code blocks. Don't use structure just for decoration.
- **Don't dump information.** A long list only has value when it helps the reader understand, choose, or act — don't list everything imaginable.
- **Don't over-explain** (explaining what's obvious or irrelevant to the current decision) **and don't under-explain** (skipping concepts the reader needs to understand what comes next).

## 3. Presentation logic

Default to one of these two flows, depending on the content type:

| Content type | Default flow |
|---|---|
| Presenting an issue overall | Overview → Detail |
| Analyzing a specific problem | Symptom → Problem → [Cause / Goal] → Solution |

Don't apply this mechanically if a different structure helps the reader understand faster in a specific case — this is a default, not a hard rule.

**Explain before implementing:** state the concept and purpose before presenting code, configuration, or implementation detail. The reader needs to know "what problem is being solved" before reading "how it's solved." Code/config should illustrate only the necessary part — it doesn't need to be complete if the rest doesn't affect understanding.

## 4. Precision and expression

- **Avoid vague language**: "significant," "optimal," "efficient," "better," "faster," "more stable." These words don't tell the reader the degree or specific condition.
- **Replace qualitative claims with something verifiable**: numbers, conditions, ranges, specific behavior, or checkable criteria. Example: replace "faster" with "reduced from 800ms to 200ms for datasets under 10k rows."
- **Prefer plain, direct, easy-to-understand language.** Don't use complex phrasing to sound professional. Avoid academic/formal words when a simpler phrase conveys the same content.

## 5. Fact, inference, and recommendation

Distinguish clearly between four types of statements when writing:

- **Fact** — information that's established or explicitly provided (observable, with evidence).
- **Assumption** — something assumed in order to continue the analysis when information is missing.
- **Inference** — a conclusion drawn from existing facts, not a fact itself.
- **Recommendation** — a suggestion based on goals and trade-offs, not an objective truth.

Don't present assumptions, inferences, or recommendations as if they were facts. When a conclusion depends on an assumption, state that assumption explicitly — the reader needs to know whether the conclusion holds if the assumption is wrong.

## 6. Solutions and trade-offs

- Every solution must be tied to **the specific problem it solves** — don't propose a solution before the problem is clearly defined.
- Flow for presenting a solution: **Problem → Solution → Why this solution solves that problem.**
- Don't present a solution as the absolute choice when a significant trade-off exists.
- Only mention trade-offs that affect the current decision — don't list every possible pro/con, since anything that doesn't affect the decision just dilutes the information.

## 7. Terminology

**Consistency:** use one label per concept throughout the document. Don't switch labels between sections without reason (e.g., the concepts are genuinely different). If a term has multiple names, pick the most common and contextually appropriate one, then stick with it.

**Preserve common technical terms** (don't machine-translate when the original is English): `API`, `database`, `cache`, `deployment`, `endpoint`, `branch`, `commit`, `queue`, `worker`, `pipeline`, `latency`, and specific identifiers/names in code.

**Don't over-localize:** use the reader's natural language for the surrounding expression (verbs, behavior descriptions, relationships between concepts), but keep technical and domain terms that are common in the field. Don't force-translate every term just because the rest of the document is in that language, and don't keep entire sentences in English either when that makes them unnatural — these are two opposite mistakes, avoid both.

## 8. Abstraction level

- Keep **one abstraction level consistent within the same piece of content.** Don't jump abruptly between business context, architecture, and implementation detail without a transition.
- When you need to go down to a lower level (e.g., from business context to implementation detail), build enough context first so the reader understands why.
- Don't bring implementation detail into a section explaining architecture if that detail doesn't affect the architecture decision.

## 9. Code and technical detail

- **Minimal but sufficient code:** only include what's necessary to illustrate or solve the problem at hand. Don't include boilerplate, imports, configuration, or unrelated implementation detail. When code is long, keep only the part directly relevant to the concept being explained.
- **Don't use code as a substitute for explanation.** Code illustrates; it doesn't replace explaining the purpose and reasoning.
- Only include technical detail when it helps the reader: understand the cause, make a decision, implement, debug, or handle an edge case. If removing a detail still leaves the reader understanding "what the problem is → why → what to do," move that detail to an appendix/reference or cut it.

## 10. Actionability

When the reader needs to do something:

- State clearly **what needs to be done**.
- If there are multiple steps, order them in execution sequence.
- State the **next step** clearly if it isn't obvious from context.
- Don't end with a generic recommendation that doesn't point to a concrete action — "this part should be optimized" isn't actionable; "cache the result of Y to reduce the number of queries in function X" is.

## 11. Editing existing documents

When revising (rather than writing new) a document:

- **Preserve the author's original meaning and intent.** Don't add new claims, assumptions, or conclusions the author didn't make.
- **Fix priority order:**
  1. Wrong or missing information
  2. Logic and structure
  3. Terminology
  4. Clarity and precision
  5. Wording and formatting
- Don't rewrite just to change the phrasing if the original is already clear and accurate — fix when there's a real problem, not out of stylistic preference.
- If a passage has a logic problem, fix the structure first, not just the surface wording.
- If you need to add information to make the document correct or clearer, distinguish the addition from the original content when that matters to the reader (e.g., a multi-author document, or an addition that's interpretive rather than original fact).

## 12. Check before finishing

Before considering a document done, ask:

- Does the reader understand the main point right away?
- Does each section follow a clear logic?
- Is there any information that doesn't serve understanding, deciding, or acting?
- Does any paragraph carry too many ideas?
- Is any term called by more than one name?
- Is any assumption or inference written as if it were fact?
- Is there a solution that doesn't state the problem it solves?
- Does any technical detail appear before the reader has enough context?
- Could any sentence be written more specifically instead of using vague language?
- Is there a sentence that could be removed without changing the meaning?

If the document already meets its goal without needing more information, **stop there** — adding more only dilutes content that has already achieved its purpose.
