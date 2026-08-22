# aidlc-srs

A skill that generates SRS (Software Requirements Specification) documents for a specific screen or feature.

## Characteristics

- **Single-screen focus:** Each run generates an SRS for 1 screen/feature, not the entire system.
- **Domain-agnostic:** Applies to any domain (finance, healthcare, retail, education, logistics...).
- **Gate-driven workflow:** 4 steps with a quality gate at each step.
- **Template-based:** Output follows a standardized template.
- **Domain-aware:** Automatically injects default NFRs when a domain is detected.

## Structure

```
aidlc-srs/
├── SKILL.md                    # Main instructions
├── README.md                   # Skill description (this file)
├── elicit-flow.md              # Flow: elicitation & context ledger (enriches STEP 0-1)
├── data-model-flow.md          # Flow: data modeling (optional, when complex)
├── nfr-flow.md                 # Flow: writing detailed NFRs (optional, when critical)
├── templates/
│   └── srs.md                  # SRS output template
└── references/
    └── domains/
        ├── INDEX.md            # Domain mapping table
        ├── general.md          # Common defaults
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

## Workflow summary

1. **STEP 0:** Receive input, confirm context (screen name, domain, scope, context ledger) — per `elicit-flow.md` Phase 1
2. **STEP 1:** Structured analysis (actors, entities, uncertainty, glossary) — per `elicit-flow.md` Phase 2-3
   - *Optional:* activate `data-model-flow.md` if entities are complex
3. **STEP 2:** Generate the SRS per the template (7 sections: Overview → BR → UI → FR → NFR → Appendix → Open Questions)
   - *Optional:* activate `nfr-flow.md` if detailed NFRs are needed
4. **STEP 3:** Verify quality gates & present to the user for review

## Activation

The skill activates when the user requests:
- Writing an SRS, spec, or specification
- Describing a screen or feature
- Functional requirements, software specification
- UI + processing logic specification
- Updating/editing an existing SRS, adding new requirements, editing FR/BR/UI
- Providing a wireframe, mockup, or Figma for structured SRS specification
