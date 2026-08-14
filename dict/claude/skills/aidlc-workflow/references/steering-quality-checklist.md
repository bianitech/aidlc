# Quality Checklist — Steering Flow

## 1. Steering Drafting (general operations)

- [ ] Repo discovery performed before drafting or updating.
- [ ] `context/steering/` contains `product.md`, `tech.md`, `structure.md`.
- [ ] Required sections are filled; inapplicable optional sections are removed.
- [ ] Boundaries are correct; global rules use `GBR-XXX`.
- [ ] Does not contain endpoint/DTO/schema/EARS acceptance criteria or feature-only rules.
- [ ] No remaining placeholders or template comments.
- [ ] Cross-model quality gate applied (if complexity requires it).
- [ ] User confirms before proceeding to the next file.

## 2. Steering Maintenance (general operations)

- [ ] Change scope classified (small vs. large).
- [ ] Only relevant sections updated; existing dialect preserved.
- [ ] User confirms before deleting steering content.
- [ ] Consistency checked across `product.md`, `tech.md`, `structure.md`.
- [ ] Quality gate applied for large changes.

## 3. Specific Checklist — product.md

- [ ] Glossary (Section 3) is the single standard, no internal conflicts
- [ ] Entity map (Section 5) only contains name/state/relationship — no detailed attributes
- [ ] Global business rules (Section 6) apply to ≥ 2 features, have stable ID GBR-XXX

## 4. Specific Checklist — tech.md

- [ ] All code examples are generic patterns, not designs for a specific feature
- [ ] Forbidden patterns do not conflict with Coding Standards
- [ ] Approved Libraries do not have multiple choices for the same purpose

## 5. Specific Checklist — structure.md

- [ ] Feature scaffolding (Section 10) is a placement pattern — not an implementation plan
- [ ] Dependency Matrix has no circular dependencies
- [ ] File Placement Rules match the Directory Structure declared in Section 2
