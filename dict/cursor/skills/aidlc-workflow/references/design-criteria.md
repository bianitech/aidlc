# Design Criteria (embed while drafting design.md)

> Apply when creating or updating `design.md`. Each criterion below must be reflected in the design — not for self-scoring, but to ensure the design is good enough before moving to tasks.

## 1. Traceability to requirements

Every technical decision (component choice, data structure, processing flow) must point back to `Requirement N`, `GBR-XXX`, or an upstream ID the requirement references. Do not design features outside the scope of approved requirements (YAGNI at the design level: no over-engineering, no abstractions/layers nobody needs yet).

## 2. Clear separation of responsibilities (SRP / SoC)

Each component/module/layer does one thing. If a component must do several things, split it — or explain clearly why it cannot. Do not mix business logic with persistence or presentation.

## 3. Explicit interfaces and contracts

Each boundary between components must have a clear contract: input, output, error type. Avoid vague prose like "component A calls component B" — specify the signature, payload, or protocol.

## 4. Error handling, retry & concurrency strategy

Define at the design level: which errors propagate up, which are handled locally, the error response format, HTTP/status code convention. **When the system has retries or concurrent processing:** define idempotency and how to avoid race conditions clearly — this is a design decision, the code phase does not invent it. Skip the retry/concurrency part if not applicable.

## 5. Security at the architecture level

Define clearly: at which layer input is validated, where authn/authz happens, how sensitive data is handled. Do not leave these to the code phase.

## 6. Logging and observability

Define which events need logging (not every single line, just the business level): important requests/responses, state transitions, critical errors. The code phase implements per this decision.

## 7. Backward compatibility

If changing a shared interface or schema, the design must state clearly: migration strategy, rollback plan, or deprecation path. Do not leave the code phase to infer it.
