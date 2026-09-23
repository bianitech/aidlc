# Peer Review Guide — Tech Lead

> Suggested **focus points** for the tech lead when reviewing the merge request. This is a **strategic and systems-level** perspective — adding what the dev cannot see for themselves, not re-confirming what the dev already did.
>
> Feedback should be commented directly on the MR, not ticked in the report file.

---

## 0. Gate — Check before reviewing code

_Mandatory. If not complete, return to dev for completion — do not review further._

- The MR includes all deliverables required by the team process (changelog, migration script, config update, related docs…).
- Dev has completed self-review Step 2 and CI passes.
- Relevant stakeholders have been notified and confirmed (reference DEV-A04).

---

## How the AI generates suggestions

The AI reads the diff of this PR and picks **2–4 specific questions** from the lenses below, prioritized by the actual risk of the change. Do not list all groups evenly — only generate questions for groups that actually appear in the diff.

**Questions must be specific and answerable by looking at the code** — avoid generic questions like "is security okay?" without pointing to a specific location.

**Do not repeat what the dev already confirmed in Step 2.** If Step 2 has passed, the tech lead does not need to re-check: tests pass (DEV-A01), business correctness (DEV-A02/A03), stakeholder notification (DEV-A04), DB safety (DEV-B), naming (DEV-C).

---

## Strategic Lenses

### Architecture & Technical Direction

Apply when the diff changes a layer/module boundary, introduces a new pattern, or contains an important design decision.

- Does the code follow the boundary/layer defined in steering without violating the dependency direction?
- Is the chosen pattern consistent with the codebase elsewhere, or does it create divergence?
- Is any technical debt being created without an explicit plan?

### Scalability & Performance

Apply when the diff has new queries, data processing, or I/O-heavy code.

- Will this query or computation scale when data volume and traffic increase significantly?
- Are there latent bottlenecks that only appear under real load?
- Does the caching strategy (if any) avoid stale data?

### Security (Independent Review)

Apply when the diff has a new endpoint, auth logic, or sensitive data handling.

- Is auth/authorization at the right level — not over-permissive, not under-restrictive?
- Does the API return sensitive information that the client doesn't need?
- Have OWASP Top 10 concerns been considered for this endpoint/flow?

### API & Contract Stability

Apply when the diff changes a public interface, endpoint, or event/message schema.

- Does the change break any client — internal or external?
- If breaking: is the migration path and communication plan clear?

### Cross-team & Cross-service

Apply when the diff touches a shared library, downstream code, or another service's API.

- Which other teams or services are affected that may not have been notified?
- Is coordinated deployment order or a feature flag needed?

### Observability & Production Readiness

Apply when the diff adds a new feature or changes an important processing flow.

- Are there sufficient logs/metrics to detect and investigate incidents when this feature goes live?
- Is there a fallback when a dependency fails?
- Is a rollback plan needed for this deployment?

### Maintainability & Knowledge Transfer

Apply when the diff introduces a new abstraction, pattern, or non-obvious complex logic.

- Is the new pattern documented so the team can follow it consistently?
- Can a new team member understand and maintain this flow in a reasonable time?
