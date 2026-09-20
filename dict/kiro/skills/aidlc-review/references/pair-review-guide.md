# Pair Review Guide — Tech Lead (Step 3)

> Suggested **focus points** for the tech lead when reviewing a merge request. This is the **strategic, systems-level** perspective — adding what the dev cannot see for themselves, not re-confirming what the dev already did.
>
> Feedback should be commented directly on the MR, not ticked into the report file.

---

## 0. Gate — Check before reviewing the code

_Mandatory. If it's not sufficient, send it back to the dev to complete — do not review further._

- The MR includes all deliverables required by the team (changelog, migration script, config update, related docs…).
- The dev has completed the Step 2 self-review and CI passes.
- Relevant stakeholders have been notified and confirmed (see DEV-A04).

---

## How the AI generates suggestions

The AI reads this PR's diff and picks **2–4 specific questions** from the list of lenses below, prioritized by the actual risk of the change. Do not list every group evenly — only generate questions for groups that actually appear in the diff.

**Questions must be specific and answerable immediately by looking at the code** — avoid generic questions like "is security OK?" without pointing to a specific place.

**Do not repeat what the dev already confirmed in Step 2.** If Step 2 passed, the tech lead does not need to re-check: tests pass (DEV-A01), business correctness (DEV-A02/A03), stakeholder notification (DEV-A04), DB safety (DEV-B), naming (DEV-C).

---

## Strategic Lenses

### Architecture & Technical Direction

Apply when the diff changes a layer/module boundary, introduces a new pattern, or contains an important design decision.

- Does the code stay within the boundary/layer defined in steering, without violating the dependency direction?
- Is the chosen pattern consistent with the codebase elsewhere, or does it create divergence?
- Is any technical debt being created without an explicit plan?

### Scalability & Performance

Apply when the diff has a new query, data processing, or I/O-heavy code.

- Will this query or computation scale when data volume and traffic grow significantly?
- Is there a potential bottleneck that only shows up under real load?
- Does the caching strategy (if any) avoid stale data?

### Security (Independent Review)

Apply when the diff has a new endpoint, auth logic, or handling of sensitive data.

- Is auth/authorization at the right level — not over-permissive, not under-restrictive?
- Does the API return sensitive information the client doesn't need?
- Has OWASP Top 10 been considered for this endpoint/flow?

### API & Contract Stability

Apply when the diff changes a public interface, endpoint, or event/message schema.

- Does the change break any client — internal or external?
- If breaking: are the migration path and communication plan clear?

### Cross-team & Cross-service

Apply when the diff touches a shared library, downstream code, or another service's API.

- Which other team or service is affected that may not have been notified?
- Do we need to coordinate deploy ordering or use a feature flag?

### Observability & Production Readiness

Apply when the diff adds a new feature or changes an important processing flow.

- Are there enough logs/metrics to detect and investigate incidents when this feature runs for real?
- Is the fallback handled when a dependency fails?
- Is a rollback plan needed for this deployment?

### Maintainability & Knowledge Transfer

Apply when the diff introduces a new abstraction, a new pattern, or non-obvious complex logic.

- Is the new pattern documented so the team can follow it consistently?
- Can a new member understand and maintain this flow within a reasonable time?
