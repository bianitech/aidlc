# Quality Checklist — Steering Flow

## 1. Steering drafting (general operations)

- [ ] Repo discovery done before drafting or updating.
- [ ] `{steering_dir}/` contains `product.md`, `tech.md`, `structure.md`.
- [ ] Required sections are filled; inapplicable optional sections are removed.
- [ ] Boundaries are correct; global rules use `GBR-XXX`.
- [ ] Contains no endpoint/DTO/schema/EARS acceptance criteria or feature-only rules.
- [ ] No leftover placeholders or template comments.
- [ ] Cross-model quality gate applied (if complexity requires it).
- [ ] User confirms before moving to the next file.

## 2. Steering maintenance (general operations)

- [ ] Change scope classified (small vs. large).
- [ ] Only relevant sections updated; existing dialect preserved.
- [ ] User confirms before deleting steering content.
- [ ] Consistency checked across `product.md`, `tech.md`, `structure.md`.
- [ ] Quality gate applied for large changes.

## 3. Specific checklist — product.md

- [ ] Glossary (Section 3) is the single standard, with no internal conflicts
- [ ] Entity map (Section 5) only has name/state/relationship — no detailed attributes
- [ ] Global business rules (Section 6) apply to ≥ 2 features, with a stable GBR-XXX ID

## 4. Specific checklist — tech.md

- [ ] All code examples are generic patterns, not the design of 1 specific feature
- [ ] Forbidden patterns do not conflict with Coding Standards
- [ ] Approved Libraries do not list multiple choices for the same purpose

## 5. Specific checklist — structure.md

- [ ] Feature scaffolding (Section 10) is a placement pattern — not an implementation plan
- [ ] Dependency Matrix has no cycles (circular dependency)
- [ ] File Placement Rules match the declared Directory Structure (Section 2)
