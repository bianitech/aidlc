# AIDLC — Shared conventions (config, spec structure, perspective)

Every skill in the `aidlc` plugin reads this file before starting work.

## Rules

1. Look for `aidlc.config.yml` at the project root.
2. File missing or key missing → use the default values in the table below. Do not create the config file yourself.
3. All paths are relative to the project root.
4. Each key is a variable of the same name (e.g. `specs_dir` → `{specs_dir}`), shared by every skill and flow file.

## Keys and default values

| Key / variable | Default | Meaning |
|----------------|---------|---------|
| `specs_dir` | `docs/specs` | Root containing all specs (see § Spec directory structure) |
| `steering_dir` | `docs/steering` | Project-level steering (`product.md`, `tech.md`, `structure.md`) |
| `template_dir` | `docs/templates` | Project templates: `testcase.xlsx` (Excel export), `testcase.md` (test case file structure) |
| `perspective_dir` | `docs/perspectives` | Project perspective files |
| `retro_dir` | `docs/retro` | Retro logs and `feedback.md` for the plugin owner (skill `retro`) |
| `review_impact_analysis` | `false` | Whether `aidlc:review` analyzes the impact scope of the code change. `true` → add the analysis step, the "Impact scope" table and the dev confirmation item to the report |

## Spec directory structure

```
{specs_dir}/
└── {spec}/                              ← {spec_dir}
    ├── SRS.md                           # shared by all teams (skill spec)
    ├── BD.md                            # shared by all teams (skill spec)
    ├── wireframes/
    ├── testcases/                       # skill testcase
    └── details/
        └── {platform}[_{subspec}]/      ← {detail_dir}
            ├── requirements.md          # skill develop — spec flow
            ├── design.md                # equivalent to TDD / Detailed Design
            ├── tasks.md
            ├── plan.md                  # skill develop — quick flow plan
            ├── fixbug_{bug}.md          # skill develop — quick flow fixbug
            ├── cr_{cr}.md               # skill develop — quick flow cr
            └── reviews/
                └── report-{task}-YYMMDD-HHmm.md   # skill review
```

### Derived variables

| Variable | Value |
|----------|-------|
| `{spec}` | Spec directory name (kebab-case, e.g. `article-management`) |
| `{spec_dir}` | `{specs_dir}/{spec}` |
| `{detail}` | Detail name: `{platform}` or `{platform}_{subspec}` (e.g. `web`, `android`, `api_comment`) |
| `{detail_dir}` | `{spec_dir}/details/{detail}` |

### Determine `{spec}`

Every artifact (including review, test case, fix bug, CR) is always tied to a spec:
1. The user names the spec → use it.
2. Not named → search `{specs_dir}/` for a spec that matches the request (by directory name, SRS/requirements, related code). Found → tell the user which spec was chosen.
3. No matching spec → create a new spec directory and tell the user its name.

### Determine `{detail}`

Applies only to artifacts inside `details/` (requirements, design, tasks, plan, fixbug, CR, review):
1. The user names the detail → use it.
2. Not named → list the directories in `{spec_dir}/details/`. Only one and it matches → use it; several → ask the user to choose.
3. No matching detail yet → propose a new name following `{platform}[_{subspec}]` and ask the user to confirm. Only add `_{subspec}` when that platform is split into several detail sets.

### SRS/BD ↔ detail relationship

- SRS and BD are shared documents for all teams. A spec can have several details: split by platform, or one platform split into several sets for incremental delivery.
- SRS/BD exist → the detail's `requirements.md` extracts BR/FR from the SRS (keeping trace IDs) for that detail's scope. Platform-specific technical requirements may be added; in that case, mark them clearly as requirements not yet in the SRS and remind the dev to ask the team to update the SRS.
- No SRS/BD (not every project has them) → create `requirements.md` directly in the detail.

## Perspective (project viewpoint)

### What it is for

A perspective is the project's own viewpoint on **how to produce** a type of artifact, written and accumulated over time by the team: where to focus, level of detail, terminology, naming conventions, common mistakes to avoid, what this project always/never does.

A perspective is **not** a source of requirements: do not add, remove or change business requirements based on a perspective.

### File per artifact

| Artifact | Skill / flow | Perspective file |
|----------|--------------|------------------|
| Review report | `review` | `{perspective_dir}/review.md` |
| Test case | `testcase` | `{perspective_dir}/testcase.md` |
| Steering (`product.md`, `tech.md`, `structure.md`) | `develop` — steering flow | `{perspective_dir}/steering.md` |
| SRS | `spec` — SRS mode | `{perspective_dir}/SRS.md` |
| BD | `spec` — BD mode | `{perspective_dir}/BD.md` |
| `requirements.md` | `develop` — spec flow | `{perspective_dir}/spec/requirements.md` |
| `design.md` | `develop` — spec flow | `{perspective_dir}/spec/design.md` |
| `tasks.md` | `develop` — spec flow | `{perspective_dir}/spec/task.md` |
| Plan | `develop` — quick flow `plan` | `{perspective_dir}/spec/plan.md` |
| Change request | `develop` — quick flow `cr` | `{perspective_dir}/spec/cr.md` |
| Fix bug | `develop` — quick flow `fixbug` | `{perspective_dir}/spec/fixbug.md` |

### When to read

- Read **right before drafting** the artifact, after reading the input (requirement, spec, steering, code under review). Do not read it at the start of the session.
- Flows that create several artifacts (e.g. `requirements.md` → `design.md` → `tasks.md`): read the perspective file of **each** artifact right before that artifact.
- Updating an existing artifact: still read the perspective, but apply it only to the part being edited — do not rewrite other parts just to match the perspective.
- File does not exist → skip it, do not ask the user, do not create it. Only the `retro` skill may create/edit perspectives (from retro logs).

### Priority order on conflict

1. The user's direct request in the current session.
2. The skill's mandatory rules: Red Flags, Gate, output format and structure, template.
3. The feature's source of truth: requirement, SRS/BD, approved spec, steering.
4. **Perspective.**
5. Default guidance and best practices in the skill's `references/`.

A perspective only overrides item 5. When ignoring a point in the perspective because it conflicts with items 1–3, briefly note the reason in the artifact's Open Questions / notes section.

### How to apply

- Adapt it to the feature at hand; do not copy the perspective verbatim into the artifact.
- Points in the perspective that are irrelevant to the current feature → skip.
- A perspective with a checklist section → use it as an additional checklist in the skill's self-review / quality gate step.

## Example `aidlc.config.yml`

Full sample file: `aidlc.config.yml` (in the same directory as this file). Only declare the keys you want to change:

```yaml
specs_dir: specs
steering_dir: docs/steering
```
