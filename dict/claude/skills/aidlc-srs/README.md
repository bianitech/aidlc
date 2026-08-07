# aidlc-srs

Skill for generating SRS (Software Requirements Specification) documents for individual screens or features.

## Features

- **Single-screen focus:** Each run generates SRS for 1 screen/feature, not the entire system.
- **Domain-agnostic:** Applicable to any domain (finance, healthcare, retail, education, logistics...).
- **Gate-driven workflow:** 4 steps with quality gate at each step.
- **Template-based:** Output follows a standardized template.
- **Domain-aware:** Automatically injects default NFRs when domain is detected.

## Structure

```
aidlc-srs/
├── SKILL.md                    # Main instruction
├── README.md                   # Skill description (this file)
├── elicit-flow.md              # Flow: elicitation & context ledger (enriches STEP 0-1)
├── data-model-flow.md          # Flow: data modeling (optional, when complex)
├── nfr-flow.md                 # Flow: detailed NFR writing (optional, when critical)
├── templates/
│   └── srs.md                  # SRS output template
└── references/
    └── domains/
        ├── INDEX.md            # Domain mapping table
        ├── general.md          # General defaults
        ├── finance.md          # Finance domain
        ├── healthcare.md       # Healthcare domain
        ├── retail.md           # Retail domain
        ├── education.md        # Education domain
        ├── logistics.md        # Logistics domain
        ├── agriculture.md      # Agriculture domain
        ├── automotive.md       # Automotive domain
        ├── government.md       # Government domain
        └── productivity.md     # Productivity domain
```

## Output

```
docs/srs/{spec-name}/
└── srs.md
```

## Workflow Summary

1. **STEP 0:** Receive input, determine context (screen name, domain, scope, context ledger) — per `elicit-flow.md` Phase 1
2. **STEP 1:** Structured analysis (actors, entities, uncertainty, glossary) — per `elicit-flow.md` Phase 2-3
   - *Optional:* Activate `data-model-flow.md` if entities are complex
3. **STEP 2:** Generate SRS per template (7 sections: Overview → BR → UI → FR → NFR → Appendix → Open Questions)
   - *Optional:* Activate `nfr-flow.md` if detailed NFR needed
4. **STEP 3:** Verify quality gates & present for user review

## Activation

Skill activates when user requests:
- Write SRS, specification, spec
- Describe screen, feature
- Functional requirements, software specification
- UI specification + processing logic
