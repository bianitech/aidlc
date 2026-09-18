# aidlc-spec

Skill for creating technical specification documents (SRS and BD) for a specific screen or feature.

## Features

- **Dual-document:** Creates both SRS (requirements) and BD (basic design) for the same feature.
- **Single-feature focus:** Each run creates an SRS or BD for 1 screen/feature, not the entire system.
- **Domain-agnostic:** Applies to any domain (finance, healthcare, retail, education, logistics...).
- **Gate-driven workflow:** Steps with a quality gate at each stage.
- **Template-based:** Output follows a standardized template.

## Structure

```
aidlc-spec/
├── SKILL.md                          # Orchestrator: routing SRS vs BD, shared conventions
├── srs-flow.md                       # SRS workflow (STEP 0–3), quality gates, rules
├── bd-flow.md                        # BD workflow (STEP 0–3), quality gates, rules
├── README.md                         # Skill description (this file)
├── templates/
│   ├── SRS.md                        # SRS output template
│   └── BD.md                         # BD output template
└── references/
    ├── srs-examples.md               # Good/Bad examples for BR, FR, UI, NFR
    ├── domains/                      # Domain knowledge files
    │   ├── INDEX.md
    │   ├── general.md
    │   ├── finance.md
    │   ├── healthcare.md
    │   ├── retail.md
    │   ├── education.md
    │   ├── logistics.md
    │   ├── agriculture.md
    │   ├── automotive.md
    │   ├── government.md
    │   └── productivity.md
    └── srs-extended-flows/           # Detailed flow files for SRS
        ├── elicit-flow.md            # Elicitation techniques + context ledger
        ├── data-model-flow.md        # Detailed data modeling
        ├── nfr-flow.md               # Writing detailed NFRs with metrics
        └── wireframe-marking-flow.md # Wireframe UI Component ID marking flow
```

## Output

```
docs/specs/{spec-name}/
├── SRS.md        ← SRS
├── SRS.docx      ← DOCX export
├── BD.md         ← BD (same directory as SRS)
└── BD.docx       ← DOCX export
```

## Workflow summary

### SRS mode

1. **STEP 0:** Receive input, determine context (screen name, domain, scope, context ledger) — per `srs-extended-flows/elicit-flow.md` Phase 1
2. **STEP 1:** Structured analysis (actors, entities, uncertainty, glossary) — per `srs-extended-flows/elicit-flow.md` Phase 2-3
3. **STEP 2:** Generate SRS per template (7 sections: Overview → BR → UI → FR → NFR → Appendix → Open Questions)
4. **STEP 3:** Verify quality gates & present for user review

### BD mode

1. **STEP 0:** Read SRS, determine triggers for each conditional section
2. **STEP 1:** Brainstorm & plan BD (architecture, flow mapping, entity model)
3. **STEP 2:** Generate BD per template (10 sections)
4. **STEP 3:** Verify quality gates & present for user review

## Wireframe support

The skill supports automatic UI Component ID annotation for the following formats (in priority order):

| Priority | Format | Method |
|----------|--------|--------|
| 1 | HTML (`.html`) | Automatic — AI injects `data-component-id` + `mark_html.py` |
| 2 | Excalidraw (`.excalidraw`) | Automatic — AI injects `customData.componentId` + `mark_excalidraw.py` |
| 3 | Image (`.png`, `.jpg`, `.gif`, `.svg`, `.webp`) | Manual |
| 4 | PDF (`.pdf`) | Manual |
| 5 | Other | Manual |

Details: `references/srs-extended-flows/wireframe-marking-flow.md`

## Activation

**SRS mode:** When the user requests writing an SRS, specifying a feature, spec, documenting a screen, functional requirements, or provides a wireframe/mockup.

**BD mode:** When the user requests writing a BD, basic design, or a high-level technical design for a feature that already has an SRS.
