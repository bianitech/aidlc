# aidlc — AI Development Lifecycle for Claude Code

English | [Tiếng Việt](README.vi.md)

## Table of contents

- [Introduction](#introduction)
  - [The problem](#the-problem)
  - [Skills](#skills)
- [1. The AI-DLC process](#1-the-ai-dlc-process)
  - [1.1. How we use AI](#11-how-we-use-ai)
  - [1.2. Roles](#12-roles)
  - [1.3. Four phases](#13-four-phases)
  - [1.4. Code quality control: 3 gates](#14-code-quality-control-3-gates)
  - [1.5. Q&A](#15-qa)
  - [1.6. Traceability and change management](#16-traceability-and-change-management)
- [2. Installation](#2-installation)
  - [2.1. Requirements](#21-requirements)
  - [2.2. Install the plugin](#22-install-the-plugin)
  - [2.3. Verify and update](#23-verify-and-update)
  - [2.4. Install recommended rules](#24-install-recommended-rules)
- [3. Project configuration](#3-project-configuration)
- [4. Recommended directory structure](#4-recommended-directory-structure)
- [5. Using the skills](#5-using-the-skills)
  - [5.1. Steering (Phase01, once per project)](#51-steering-phase01-once-per-project)
  - [5.2. Create documents (Phase02): aidlc:spec](#52-create-documents-phase02-aidlcspec)
  - [5.3. Create test cases (Phase02, Tester): aidlc:testcase](#53-create-test-cases-phase02-tester-aidlctestcase)
  - [5.4. Develop (Phase03): aidlc:develop](#54-develop-phase03-aidlcdevelop)
  - [5.5. Review (Phase03–04): aidlc:review](#55-review-phase0304-aidlcreview)
- [6. Automatic behavior (hooks)](#6-automatic-behavior-hooks)
- [7. Perspective and retro](#7-perspective-and-retro)
- [8. FAQ](#8-faq)

## Introduction

The `aidlc` plugin helps Claude Code follow the AI-DLC process: create documents → create test cases → develop → review.

### The problem

The `aidlc` plugin targets a general problem: a system usually consists of several smaller projects owned by several teams. E.g. starting from the requirements for a sales system, the team may have to build an API, an admin dashboard, a storefront and a mobile app. One feature (e.g. ordering) touches several projects at once, so each team easily understands the requirements differently, documents end up scattered, and changes are hard to trace. The plugin handles this as follows:

- Each feature has **one** spec directory: the SRS, BD and test cases are shared by all teams, so BrSE / BA, Tech Lead, Devs and Testers read from the same source.
- Implementation is split per project (detail), e.g. `api`, `dashboard`, `shop`, `mobile`. Each team has its own requirements / design / tasks, all traced back to the same SRS.
- Each project has its own steering (tech stack, code structure), plus one `overview.md` describing how the projects relate, so Claude codes according to each project's conventions.

> Note: the plugin works just as well for a single-project system. In that case `overview.md` lists only one project and each spec has only one detail.

### Skills

The plugin has 5 skills, each covering one group of work in the process (phases in section 1.3, usage in section 5):

| Skill | Command | Phase |
| --- | --- | --- |
| `spec` | `/aidlc:spec` | Phase02: write SRS, BD; export DOCX |
| `develop` | `/aidlc:develop` | Phase01 (steering / TDD), Phase03–04: requirements → design → tasks → code; fixbug, CR |
| `testcase` | `/aidlc:testcase` | Phase02 (Tester): generate test cases; export Excel |
| `review` | `/aidlc:review` | Phase03–04: review code, generate a report for devs and tech leads |
| `retro` | `/aidlc:retro` | Any time: update perspectives from the retro log |

Typing a command is not required: speak naturally ("write an SRS for the login screen", "review the code I just changed") and Claude picks the skill. Type the command when Claude picks the wrong skill.

Detailed plugin documentation: [plugins/aidlc/README.md](plugins/aidlc/README.md).

---

## 1. The AI-DLC process

### 1.1. How we use AI

- Whatever AI can do is delegated to AI: analysis, document generation, code generation, test script generation, first-pass review.
- Humans orchestrate, following the HITL (Human-in-the-loop) model:
  - **Before AI works:** steer it with skills, prompts, content outlines. E.g. before coding there must be a DD / fixbug / CR document for AI to generate from.
  - **After AI works:** humans are the mandatory quality gate for every AI output.

```mermaid
flowchart LR
  N0["Human steers"]
  N1["AI executes"]
  N2["Human reviews (gate)"]
  N3["Approved output"]
  N0 --> N1 --> N2 --> N3
```

Not accepted → feedback to AI to update.

### 1.2. Roles

The process assumes a project team with the separate roles below. In a small project where one person holds several roles (or even all of them), you carry out every activity described in this document for the roles you hold.

| Role | Responsibilities |
| --- | --- |
| **Customer** | Provides the BRD; confirms the HLR and UI design; answers business Q&A; performs acceptance (UAT) |
| **PM** | Scope, planning, task assignment; settles scope on requirement changes / CRs; reports; decides on releases |
| **BrSE / BA** | Bridge to the customer: receives the BRD, writes the HLR / NFR, writes the SRS; clarifies Q&A with the customer |
| **Tech Lead** | Decides Solution Direction, Infrastructure → writes SAD, TDD (steering); approves SRS, Design DB / API, BD, DD; peer reviews PRs (Gate 3) |
| **Dev** | Writes Design DB / API, BD, DD; codes, self-reviews, self-tests, fixes bugs; writes autotest scripts when the team has no Tester with automation skills |
| **Designer** | UI design, wireframes / HTML in `docs/UI/` |
| **QA Lead** | Builds the test plan; confirms test cases, expected results, acceptance criteria, test evidence; test report |
| **Tester** | Generates test cases; writes autotest scripts (if skilled in automation); runs tests, checks evidence, exploratory testing, reports bugs |

Peer review is not a separate role: the reviewer is a member **with the same expertise who is not the author** (e.g., another Dev reviews a Dev's code, another Tester reviews test cases). This document writes them as "Dev (peer)", "Tester (peer)", "BrSE / BA (peer)".

> - SAD (Software Architecture Document), whole-system scope: overall architecture, interaction between modules, communication protocols, infrastructure (network, message broker, database / cache), data flows and cross-service error handling, security, observability.
> - TDD (Technical Design Document), per module / service: tech stack, required libraries, source code structure, naming, cross-cutting concerns, coding conventions, NFR, unit tests. In the plugin, this content lives in the steering `tech.md`, `structure.md` of `{project}` (section 5.1).
> - DD (Detail Design), class / function scope: details the BD solution down to class diagrams, function-level sequences, pseudocode / algorithms, query / cache optimization, unit test list. In the plugin it corresponds to the detail's `design.md`.

### 1.3. Four phases

A feature goes through 4 phases; each phase ends with output approved by a human:

| Phase | Content | Output | Done by |
| --- | --- | --- | --- |
| **Phase01:** Direction | BRD, SAD, TDD | Approved documents | Customer provides the BRD; Tech Lead writes SAD, TDD (steering); PM plans |
| **Phase02:** Analysis & Design | Design DB / API, HLR + NFR -> SRS, BD, UI design, test cases | Approved documents | BrSE / BA: HLR, SRS; Dev: Design DB / API, BD; Designer: UI design; Tester: test cases. Tech Lead, QA Lead approve |
| **Phase03:** Develop | DD → code, autotest scripts | Merged PR | Dev + AI; autotest scripts: Tester or Dev (section 1.2). Tech Lead reviews |
| **Phase04:** Test & Handover | Autotest, evidence, fixbug, report, sprint PR | Release | Tester tests, Dev fixes bugs, QA Lead confirms; Tech Lead reviews PR; PM releases; customer accepts |

**Phase02** (`aidlc:spec`):

```mermaid
flowchart LR
  N0["Approved BRD, SAD, TDD"]
  N1["BrSE / BA: Write HLR, NFR, study, clarify"]
  N2["AI skill: Generate documents (SRS: BrSE / BA, BD: Dev)"]
  N3["Q&A (if needed)"]
  N4["Gate 1: Self-review"]
  N5["Gate 2: Internal peer review"]
  N6["Gate 3 (Tech Lead): Approve"]
  N0 --> N1 --> N2 --> N3 --> N4 --> N5 --> N6
```

**Phase02 — Tester** (`aidlc:testcase`):

```mermaid
flowchart LR
  N0["Approved SRS / BD"]
  N1["AI: Generate test cases"]
  N2["Q&A (if needed)"]
  N3["Gate: Self-review + Tester (peer)"]
  N4["Gate (QA Lead): Confirm test cases, expected results, acceptance criteria"]
  N0 --> N1 --> N2 --> N3 --> N4
```

**Phase03** (`aidlc:develop`, `aidlc:review`):

```mermaid
flowchart LR
  N0["Approved docs"]
  N1["AI: Generate DD + tasks"]
  N2["Q&A (if needed)"]
  N3["Gate (Tech Lead): Review DD"]
  N4["AI: Generate code + autotest scripts"]
  N5["Code review (3 gates)"]
  N6["Dev: Self-test"]
  N7["PR merged"]
  N0 --> N1 --> N2 --> N3 --> N4 --> N5 --> N6 --> N7
```

**Phase04:** run autotests → Tester checks evidence → QA Lead confirms → Dev fixes bugs (`aidlc:develop` quick flow) → QA Lead test report → sprint PR → Tech Lead reviews → PM releases → customer acceptance. Do not fully trust autotest results: Testers still apply other strategies (exploratory, manual for important cases).

### 1.4. Code quality control: 3 gates

AI-generated code must pass 3 review gates before merging; each gate catches a different kind of issue:

```mermaid
flowchart LR
  N0["AI: Generate code"]
  N1["Gate 1: AI review"]
  N2["Gate 2: Dev self-review"]
  N3["Gate 3: Peer review"]
  N4["Merge"]
  N0 --> N1 --> N2 --> N3 --> N4
```

| Gate | Done by | Focus |
| --- | --- | --- |
| AI review | Independent AI agent (`aidlc:review`) | Conventions, style, common mistakes → report and auto-fix |
| Dev self-review | Developer | Checklist of what AI cannot verify on its own: real integration, implicit business rules, cross-team |
| Peer review | Tech Lead / Dev (peer) | Whether the Dev followed the process, whether DD and code handle system-level risks |

### 1.5. Q&A

Resolve at the lowest level: self-research (docs, AI) → ask another team member → ask the Lead of that expertise (Tech Lead / QA Lead) → business questions go to the BrSE / BA, who asks the customer when needed. All questions and answers are stored in `docs/QAs/{feature}.md` for traceability and as AI input.

### 1.6. Traceability and change management

- Every document has `version` and `status` (draft → reviewed → approved → implemented).
- A document based on another one records `based-on` with that file's version.
- Every document change is logged in `CHANGELOG.md`.

Frontmatter generated by the plugin:

```yaml
---
name: bd-some-spec
version: 1.1.0
description:
based-on: docs/specs/some-spec/SRS.md version 1.0.0
author:
created-at:
reviewer:
reviewed-at:
status: draft # reviewed | approved | implemented
---
```

Traceability chain:

```mermaid
flowchart LR
  N0["BRD (provided by the customer)"]
  N1["HLR v1.2.0"]
  N2["SRS / BD (based-on HLR)"]
  N3["requirements, design, tasks (based-on SRS)"]
  N4["Code, Test cases (ref tasks / SRS)"]
  N0 --> N1 --> N2 --> N3 --> N4
```

- **Requirement changes:** BrSE / BA updates `HLR.md` → notify the team (changed files, summary) → AI analyzes impact from the `based-on` chain + versions → Tech Lead assesses impact → PM settles scope. Unfinished features: update the documents and continue; finished features: create a CR (`aidlc:develop`).
- **Late-found issues** (code / test cases diverge from documents): report to the Tech Lead (code) / QA Lead (test cases) → AI + reviewer update the documents and `CHANGELOG.md`. Documents must always reflect the actual system.

---

## 2. Installation

Follow these steps in order: check the requirements (2.1) → install the plugin (2.2) → verify (2.3). Section 2.4 is optional but recommended.

### 2.1. Requirements

- Claude Code or the Claude VS Code extension
- Node.js (runs the plugin's hooks)
- Python 3, only for exporting files:
  - DOCX (SRS / BD): `pip install python-docx`
  - Excel (test cases): `pip install openpyxl`
  - Marking HTML wireframes: `pip install beautifulsoup4`

### 2.2. Install the plugin

This repo is set up as a Claude marketplace. The instructions below install the plugin in the user scope, available in every project on the machine. You can choose another scope when installing. Each team member installs it on their own machine. Choose **one** of the following three options:

#### Option 1: Command line

Run these two commands from any directory:

```bash
claude plugin marketplace add https://github.com/bianitech/aidlc.git
claude plugin install aidlc@biani-aidlc
```

With a Claude session open, type `/reload-plugins` to load the plugin, no restart needed.

#### Option 2: VS Code extension UI

1. Open the project in VS Code, open Claude, type `/plugins`.
2. **Marketplaces** tab: add the marketplace `https://github.com/bianitech/aidlc.git`.
3. **Plugins** tab: select `aidlc`, click **Install**, then choose a scope.

#### Option 3: Ask Claude to install it with a prompt

Send the following prompt to Claude; Claude runs the commands of option 1 itself:

```text
Install the aidlc plugin: add the marketplace https://github.com/bianitech/aidlc.git and install the plugin aidlc@biani-aidlc, both in the user scope.
```

Once installed, type `/reload-plugins` to load the plugin.

### 2.3. Verify and update

The installation succeeded when:

- Typing `/aidlc:` shows the 5 commands `develop`, `spec`, `testcase`, `review`, `retro`.
- Typing `/hooks` shows the plugin's hooks.

When the plugin has a new release:

- Run `claude plugin marketplace update biani-aidlc`, then `/reload-plugins` or open a new session.
- Or send the prompt `update aidlc plugin` so the AI agent runs the update command itself, then type `/reload-plugins`.

### 2.4. Install recommended rules

Rules are instructions Claude always follows in every conversation. The plugin does not bundle any rules, but installing the rules below is recommended: they help Claude reply in the right language and concisely, write lean code that follows the project structure, and save context when using skills.

| Rule | Content |
| --- | --- |
| [communication.md](rules/communication.md) | Reply and write documents in the user's language; file names and identifiers in English; concise answers |
| [coding-principles.md](rules/coding-principles.md) | Coding principles: follow the project structure, KISS, DRY, SRP, YAGNI, conventions |
| [context-optimization.md](rules/context-optimization.md) | Do not re-invoke a skill already loaded in the conversation |

To install them, run from any directory:

```bash
git clone --depth 1 https://github.com/bianitech/aidlc.git /tmp/aidlc
mkdir -p ~/.claude/rules && cp /tmp/aidlc/rules/*.md ~/.claude/rules/
```

- The rules are installed in the user scope and apply to every project on the machine.
- To drop a rule you do not need, delete its file from `~/.claude/rules/`.

---

## 3. Project configuration

`aidlc.config.yml` is the plugin's optional configuration file. It declares where the plugin reads / writes documents (steering, specs, templates, perspectives, retro) and turns some features on / off. You only need it when the project already has its own directory layout, different from the recommended structure in section 4.

Without this file, the plugin uses the defaults in the table below. New projects should keep the defaults and do not need the file.

To configure, copy [plugins/aidlc/shared/aidlc.config.yml](plugins/aidlc/shared/aidlc.config.yml) to the project root and keep only the keys you need to change:

| Key | Default | Meaning |
| --- | --- | --- |
| `specs_dir` | `docs/specs` | One spec per feature: `HLR.md`, SRS, BD, test cases, details |
| `steering_dir` | `docs/steerings` | `overview.md` (whole system) and `{project}/` (`product.md`, `tech.md`, `structure.md`) |
| `template_dir` | `docs/templates` | `testcase.xlsx` (Excel export template), `testcase.md` |
| `perspective_dir` | `docs/perspectives` | Perspective per document type |
| `retro_dir` | `docs/retro` | Retro log and feedback for the plugin owner |
| `review_impact_analysis` | `false` | `true`: the review report adds an impact scope table |

---

## 4. Recommended directory structure

The whole tree below is the recommended structure, using the default values of `aidlc.config.yml` (to change paths, edit the config, section 3).

- No annotation: the aidlc plugin reads / writes it.
- `[outside aidlc]`: a convention of the AI-DLC process (section 1); the plugin does **not** read / write it. The team creates and maintains it; to have Claude use it, give the path in the command (e.g. `input: docs/specs/{spec}/HLR.md`).
- `(optional)`: if missing, the plugin skips it or uses defaults.

```text
project-root/
├── aidlc.config.yml                       # (optional) plugin configuration, section 3
└── docs/
    ├── CHANGELOG.md                       # [outside aidlc] log of every document change
    │
    ├── steerings/                         # steering_dir — aidlc:develop (steering flow)
    │   ├── overview.md                    # whole system + agreed terminology, under 100 lines
    │   └── {project}/                     # one directory per project
    │       ├── product.md                 # entry point: domain, business + Steering Map (Section 0)
    │       ├── tech.md                    # tech stack, coding standards
    │       ├── structure.md               # architecture, code directory structure
    │       └── details/                   # (optional) specific cases, one file per topic
    │           ├── entity-map.md
    │           ├── core-flows.md
    │           ├── code-examples.md
    │           └── deployment.md
    │
    ├── specs/                             # specs_dir
    │   └── {spec}/                        # one spec per feature
    │       ├── HLR.md                     # [outside aidlc] written by the BrSE / BA (Phase02)
    │       ├── SRS.md                     # aidlc:spec
    │       ├── BD.md                      # aidlc:spec
    │       ├── wireframes/                # aidlc:spec
    │       ├── testcases/                 # aidlc:testcase
    │       │   └── {name}.md              # Excel export: {name}-{version}.xlsx
    │       └── details/
    │           └── {project}[_{subspec}]/ # detail
    │               ├── requirements.md    # aidlc:develop (spec flow)
    │               ├── design.md          # equivalent to DD
    │               ├── tasks.md
    │               ├── plan.md            # aidlc:develop (quick flow)
    │               ├── fixbug_{bug}.md
    │               ├── cr_{cr}.md
    │               └── reviews/
    │                   └── report-{scope}-YYMMDD-HHmm.md   # aidlc:review
    │
    ├── perspectives/                      # perspective_dir (each file optional), section 7
    │   ├── steering.md                    # overview, product, tech, structure
    │   ├── SRS.md
    │   ├── BD.md
    │   ├── testcase.md
    │   ├── review.md
    │   └── spec/
    │       ├── requirements.md
    │       ├── design.md
    │       ├── task.md
    │       ├── plan.md
    │       ├── cr.md
    │       └── fixbug.md
    │
    ├── templates/                         # template_dir
    │   ├── testcase.xlsx                  # (optional) Excel export template
    │   └── testcase.md                    # (optional) test case file structure
    │
    ├── retro/                             # retro_dir — written by the hook, processed by aidlc:retro
    │   ├── {date}-{session}.yml           # retro log
    │   └── feedback.md                    # feedback for the plugin owner
    │
    ├── QAs/                               # [outside aidlc] Q&A
    │   ├── {feature}.md
    │   └── common.md
    ├── UI/                                # [outside aidlc] UI design in HTML, input for AI code generation
    └── audits/                            # [outside aidlc] issue logs, data for quality improvement
        ├── bugs/{feature}.md
        └── issues/{feature}.md
```

**Steering:**

- `overview.md`: what the system does, the project list (`{project}` directory name, role, stack, code path), which project calls which, the project's agreed terminology and shared `GBR-XXX`. A system with a single project still uses this structure.
- Claude always reads `overview.md` + `{project}/product.md`; when writing / changing code it also reads `tech.md`, `structure.md`; files in `details/` are read only when the current work matches the "When to read" column of the Steering Map.
- `{project}/` contradicts `overview.md` → `{project}/` wins.

**Spec:**

- Each feature is one spec. SRS / BD are shared by all teams; requirements / design / tasks are split by **detail** (`{project}` or `{project}_{subspec}`, e.g. `dashboard`, `ft-js`, `lambdas_report`). `{project}` matches the `steerings/{project}/` directory name so Claude reads the right steering; add `_{subspec}` only when one project is split into several detail sets.
- No spec named: Claude finds a matching spec; if none, it creates a new spec and reports the name.
- No detail named: if the spec has one detail it is used; if several, Claude asks; if none yet, Claude proposes a name for you to confirm.

---

## 5. Using the skills

Every AI output must pass a human review gate. The skills always stop at each step for the person running the skill to approve; do not confirm the next step until you agree.

| Phase | Skill | Run by | Review gate |
| --- | --- | --- | --- |
| Phase01: Steering (TDD) | `aidlc:develop` (steering) | Tech Lead | Tech Lead approves each file |
| Phase02: Create documents | `aidlc:spec` | SRS: BrSE / BA; BD: Dev | Self-review → Internal peer review → Tech Lead approves |
| Phase02: Create test cases | `aidlc:testcase` | Tester | Self-review → Tester (peer) → QA Lead confirms |
| Phase03: Develop | `aidlc:develop` | Dev | Tech Lead reviews DD → code review (section 5.5) |
| Phase03–04: Review | `aidlc:review` | Dev | AI review → Dev self-review → Peer review |

### 5.1. Steering (Phase01, once per project)

Steering is the shared project knowledge Claude reads before working, stored in `docs/steerings/`:

- `overview.md`: the whole system — the project list, where each project lives and how they relate.
- `{project}/`: one set per project with `product.md` (domain), `tech.md` (tech stack), `structure.md` (code structure).

When working on a detail, Claude reads `overview.md` and the steering of the matching `{project}`.

```text
/aidlc:develop create steering for this project
```

Claude analyzes the code / README, drafts `overview.md` first and stops for the Tech Lead to approve the project list. Then, for each project, it drafts `product.md` → `tech.md` → `structure.md` in turn, stopping at each file for approval.

- Add a new project: `/aidlc:develop create steering for project {project}`
- Project changes (new stack, architecture change): `/aidlc:develop update tech.md of {project} ...`

### 5.2. Create documents (Phase02): `aidlc:spec`

Responsibilities:

| Who | Action |
| --- | --- |
| BrSE / BA | SRS: study, clarify the HLR; run the skill; self-review (Gate 1); answer business Q&A |
| Dev | BD: run the skill once the SRS is approved; self-review (Gate 1) |
| BrSE / BA (peer), Dev (peer) | Internal peer review of the SRS / BD (Gate 2) |
| Tech Lead | Approve (Gate 3), answer technical Q&A |

Input: `docs/specs/{spec}/HLR.md`, Q&A in `docs/QAs/`, wireframes / HTML in `docs/UI/`.

```text
/aidlc:spec write SRS for {spec}, input: docs/specs/{spec}/HLR.md, wireframe: docs/UI/{feature}/
/aidlc:spec write BD for {spec}
/aidlc:spec edit the SRS of {spec}: add a max title length validation of 100 characters
/aidlc:spec export the SRS of {spec} to Word
```

- SRS: Claude clarifies requirements, builds an outline and a requirement → FR traceability table, generates the SRS from the template, self-checks against the checklist, then presents it for approval.
- BD: written after the SRS is approved, generated in the same spec directory.
- If the file already exists, the skill switches to edit mode.
- Export DOCX only after the document is approved.

### 5.3. Create test cases (Phase02, Tester): `aidlc:testcase`

Responsibilities:

| Who | Action |
| --- | --- |
| Tester | Run the skill, self-review, move Open Questions to Q&A, export Excel |
| Tester (peer) | Peer review test cases |
| QA Lead | Confirm test cases, expected results, acceptance criteria |

Input: approved SRS / BD. Claude reads in the order `SRS.md` → `BD.md` → `details/*/requirements.md`.

```text
/aidlc:testcase write test cases for {spec}
/aidlc:testcase write test cases for {spec}, detail dashboard
/aidlc:testcase update test cases of {spec}: Q&A #3 has been answered
/aidlc:testcase export test cases of {spec} to Excel
```

- Output: `{spec}/testcases/{name}.md`. Claude picks how to split files (whole spec, per detail, per business group) and reports back.
- Test cases are split into 8 groups (Navigation, Permission, UI, State / Flow, Logic, Performance, Security, Impact), use 4 techniques EP / BVA / ST / EG, with requirement ↔ test case traceability.
- Unclear points go into the **Open Questions** section, with no test cases generated for them. Move the questions to `docs/QAs/{feature}.md`; once answered, run the update command.
- Excel: file `{name}-{version}.xlsx`. If `docs/templates/testcase.xlsx` exists, the export uses that template.
- After a bug fix: "create test cases for the bug just fixed" to add test cases.

### 5.4. Develop (Phase03): `aidlc:develop`

Responsibilities:

| Who | Action |
| --- | --- |
| Dev | Run the skill, approve `requirements.md` → `design.md` → `tasks.md`, have AI code, self-test |
| Tech Lead / Dev (peer) | Review `requirements.md`, the DD (`design.md`), and the code before merging |

**New feature (spec flow).** Input: approved SRS / BD.

```text
/aidlc:develop create spec for {spec}, detail dashboard
```

Claude drafts `requirements.md` → `design.md` → `tasks.md` in turn, **stopping at each step for your approval** (DD review gate). `requirements.md` extracts BR / FR from the SRS, keeping their IDs for traceability; platform-specific technical requirements are flagged so the team can update the SRS.

After `tasks.md` is approved:

```text
/aidlc:develop implement the tasks of {spec}/dashboard
```

Claude codes in the order of `tasks.md`, ticks `[x]` on each task, then runs the quality gate and fixes the code until it passes.

**Fixbug, CR, small feature (quick flow).**

```text
fix bug: cannot save an article when the title contains emoji
small CR: add a copy-link button to articles
```

Claude drafts one file (`fixbug_{bug}.md`, `cr_{cr}.md` or `plan.md`) in the matching detail and waits for approval before coding. If the scope turns out larger than expected, Claude proposes switching to the spec flow. Very small changes (a text fix, an obvious condition) are edited directly, without a file.

### 5.5. Review (Phase03–04): `aidlc:review`

Responsibilities:

| Who | Action |
| --- | --- |
| Dev | Run the skill in a new session (Gate 1: AI review), fix per the report, go through the Domain Review checklist (Gate 2) |
| Tech Lead / Dev (peer) | Peer review the PR (Gate 3), using the report's Architecture Review section |

Review in a **new session**: the session that wrote the code has a hard time seeing its own mistakes.

```text
/aidlc:review review the code just written for {spec}/dashboard
/aidlc:review review against fixbug_{bug}.md
review again        # after fixing per the report
```

The report has 3 sections, each for a different reader:

| Section | Used by | Content |
| --- | --- | --- |
| Code Review | Dev | Issues found and verified by AI, classified Critical / Required / Consider / Nit / FYI |
| Domain Review | Dev | Checklist of points AI often misses, for the dev to check |
| Architecture Review | Tech Lead / Dev (peer) | Checklist of system-level questions for the peer reviewer, ticked `[x]` once considered |

- Output: `{detail}/reviews/report-{scope}-YYMMDD-HHmm.md`. Named by scope: `report-{function}`, `report-full`, `report-plan`, `report-cr-{cr}`, `report-fixbug-{bug}`.
- "Review again" updates the same report and keeps the history of each round.
- The report is input for the 3 code review gates (section 1.4); it does not replace human review.

---

## 6. Automatic behavior (hooks)

Besides the skills you invoke, the plugin runs some behaviors automatically at these points:

| When | What the plugin does |
| --- | --- |
| Session start | Loads the AIDLC rules, treats steering as project rules |
| Claude just created `details/*/tasks.md` | Asks once: do you want to create test cases |
| End of a turn with code changes | For significant changes, suggests review and test cases |
| End of a turn, session used an aidlc skill | If you just corrected / criticized a skill's output, Claude writes a retro log |

Each suggestion is asked only once; decline and Claude does not bring it up again. To turn everything off: disable the plugin with `/plugin`.

---

## 7. Perspective and retro

**Perspective** is the team's notes on how to produce each document type (focus points, level of detail, terminology, common mistakes), stored in `docs/perspectives/` (`SRS.md`, `BD.md`, `testcase.md`, `review.md`, `spec/*.md`, ...). Claude reads the matching file before drafting. A perspective is not a source of business requirements.

**Retro:** when you correct, criticize or make Claude redo a skill's output, Claude writes a retro log to `retro_dir`. Run periodically:

```text
/aidlc:retro
```

Claude folds the lessons into perspectives and writes feedback for the plugin owner.

---

## 8. FAQ

**Claude does not call the right skill?** Type the command directly (`/aidlc:spec`, ...) or say explicitly "use the aidlc:spec skill".

**No `/aidlc:` commands?** Check that the plugin is installed (section 2.2) and type `/reload-plugins`.

**Want to stop at a draft, no coding yet?** Spec flow and quick flow always stop for approval. Just do not confirm the next step.

**Steering contradicts the project's CLAUDE.md / rules?** CLAUDE.md and `.claude/rules/` win; the non-conflicting parts of steering still apply.
