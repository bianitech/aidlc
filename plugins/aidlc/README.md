# aidlc — AI Development Lifecycle for Claude Code

A plugin that helps Claude work through a documented process: understand the project (steering) → specify (SRS/BD) → design and split tasks for each team → code → test cases → review. All documents of a feature live in one directory, so BAs, devs, testers and tech leads read from the same source.

| Skill | Command | Use when |
|-------|---------|----------|
| `develop` | `/aidlc:develop` | Create steering; write requirements → design → tasks then code; fix bugs, change requests, small features |
| `spec` | `/aidlc:spec` | Write SRS, BD for a screen/function; export DOCX |
| `testcase` | `/aidlc:testcase` | Generate test cases from SRS/BD/requirements; export Excel |
| `review` | `/aidlc:review` | Review code, generate a report with checklists for devs and tech leads |
| `retro` | `/aidlc:retro` | Update perspective from the retro log (the log is written automatically when you correct Claude's output); write feedback for the plugin owner |

Typing a command is not required: speak naturally ("write an SRS for the login screen", "review the code I just changed") and Claude picks the right skill.

---

## 1. Installation

**Requirements**

- Claude Code (Node.js is already included — the plugin's hooks run on Node).
- Python 3 — only needed for exporting files:
  - DOCX (SRS/BD): `pip install python-docx`
  - Excel (test cases): `pip install openpyxl`
  - Marking HTML wireframes: `pip install beautifulsoup4`

### Try it without installing (one session)

`--plugin-dir` takes the plugin root (the directory that contains `.claude-plugin/plugin.json`), not a git URL:

```bash
# Vietnamese version
claude --plugin-dir <ai-skills>/source/plugins/aidlc

# English version
claude --plugin-dir <ai-skills>/dict/claude/plugins/aidlc
```

### Install at project scope (CLI and VS Code extension)

The `ai-skills` repo is a marketplace named `ai-skills` (declared in `.claude-plugin/marketplace.json`; the plugin comes from `dict/claude/plugins/aidlc`). Pick one of two ways.

**Option 1: command line.** Run in a terminal, at the root of the project that will use the plugin:

```bash
claude plugin marketplace add <git-url-or-path-to-ai-skills> --scope project
claude plugin install aidlc@ai-skills --scope project
```

**Option 2: UI.** Open the project that will use the plugin, then:

1. Open the plugin manager (Manage Plugins, or type `/plugins` in a Claude session).
2. In the **Marketplaces** tab, add a marketplace whose value is the path to the directory that contains `.claude-plugin/` (the root of the `ai-skills` repo), or the repo's git URL.
3. In the **Plugins** tab, select the `aidlc` plugin, click **Install** and choose the **project** scope.

- The configuration is written to the project's `.claude/settings.json`. Commit this file so the whole team shares it.
- Prefer a git URL for teams. A local path only works on machines that have that exact path.
- To use it only for yourself in this project: replace `--scope project` with `--scope local` (written to `.claude/settings.local.json`).
- Installed from a terminal while a Claude session is open: type `/reload-plugins` to load the plugin, no restart needed.
- Update when the plugin has a new release: `claude plugin marketplace update ai-skills`. A marketplace added from a local path is read in place, so changes take effect in the next session or after `/reload-plugins`.

### After installing

Type `/aidlc:` to see the 5 commands. Type `/hooks` to confirm the plugin's hooks are loaded.

---

## 2. Quick start

1. **(Optional) Create a config.** Copy [`shared/aidlc.config.yml`](shared/aidlc.config.yml) to the project root and keep only the keys you need to change. No file → defaults are used.
2. **Create steering for the project** (once, update when the project changes):
   ```text
   /aidlc:develop create steering for this project
   ```
   Claude analyzes the code/README, drafts `product.md` → `tech.md` → `structure.md` in turn at the rule level (specific cases split into `details/`), and stops for you to approve each file.
3. **Build your first feature** — see [section 5](#5-typical-workflow).

---

## 3. Configuration — `aidlc.config.yml`

Place it at the project root. All paths are relative to the project root.

| Key | Default | Meaning |
|-----|---------|---------|
| `specs_dir` | `docs/specs` | Root containing all specs |
| `steering_dir` | `docs/steerings` | Steering: `overview.md` (whole system, under 100 lines) + `{project}/` (`product.md` as the entry point, `tech.md`, `structure.md`, optional `details/`) |
| `template_dir` | `docs/templates` | Project templates: `testcase.xlsx` (Excel export), `testcase.md` (test case file structure) |
| `perspective_dir` | `docs/perspectives` | The project's perspective files (see [section 6](#6-perspective--project-viewpoint)) |
| `retro_dir` | `docs/retro` | Retro log and feedback for the plugin owner (see [section 6.1](#61-retro--auto-updating-perspective)) |

Example that only changes the spec directory:

```yaml
specs_dir: specs
```

---

## 4. Spec directory structure

Each feature is one spec directory. Shared business documents sit at the spec level; design and implementation are split by **detail**.

```
{specs_dir}/
└── article-management/                  # one spec = one feature
    ├── SRS.md                           # shared by all teams      (aidlc:spec)
    ├── BD.md                            # shared by all teams      (aidlc:spec)
    ├── wireframes/
    ├── testcases/                       #                            (aidlc:testcase)
    └── details/
        ├── web/                         # one detail = one implementation set
        │   ├── requirements.md          #                            (aidlc:develop)
        │   ├── design.md                # equivalent to TDD / Detailed Design
        │   ├── tasks.md
        │   ├── plan.md                  # quick flow: small feature
        │   ├── fixbug_{bug}.md          # quick flow: fix bug
        │   ├── cr_{cr}.md               # quick flow: change request
        │   └── reviews/
        │       └── report-{task}-YYMMDD-HHmm.md   #                  (aidlc:review)
        ├── android/
        └── api_comment/
```

**Detail naming:** `{project}` or `{project}_{subspec}`. `{project}` matches the project's steering directory (`{steering_dir}/{project}/`), which Claude uses to read the right steering.

- One team builds the whole feature → `web`, `android`, `api`.
- One team splits the feature into several rounds → add `_{subspec}`: `api_post`, `api_comment`.

**General rules**

- Every document (including test cases, reviews, bug fixes) always belongs to a spec. If you don't name one, Claude finds a matching spec; if there is none, it creates a new spec and tells you its name.
- Detail not stated: if the spec has only one detail, it is used; if it has several, Claude asks; if there is none yet, Claude proposes a name for you to confirm.
- Projects that don't do SRS/BD can still use it: `requirements.md` is written directly in the detail.
- With an SRS: each detail's `requirements.md` extracts BR/FR from the SRS (keeping IDs for traceability). A detail may add project-specific technical requirements; Claude marks these items so the dev can tell the team to update the SRS.

---

## 5. Typical workflow

### 5.1. New feature, multiple teams

```text
/aidlc:spec write an SRS for the article management function, wireframes in designs/article/
/aidlc:spec write a BD for article-management
```

After the SRS/BD is approved, each team runs it for its own detail:

```text
/aidlc:develop create spec for article-management, detail android
```

Claude drafts `requirements.md` → `design.md` → `tasks.md`, **stopping at each step for your confirmation**. Then:

```text
/aidlc:develop implement the tasks of article-management/android
```

### 5.2. Fix bug, change request, small feature (Quick Flow)

```text
fix bug: cannot save an article when the title contains emoji
```

Claude drafts a single file (`fixbug_{bug}.md`, `cr_{cr}.md` or `plan.md`) in the corresponding detail and waits for your approval before coding. If the actual scope turns out larger than expected, Claude proposes switching to the full spec flow.

Very small changes (changing text, fixing one obvious condition) → Claude edits directly without creating a file.

### 5.3. Test cases

```text
/aidlc:testcase write test cases for article-management
/aidlc:testcase export excel test cases for article-management
```

Claude reads in the order `SRS.md` → `BD.md` → `details/*/requirements.md` and writes to `{spec}/testcases/{name}.md` (edited in place when updating; the exported Excel file is `{name}-{version}.xlsx`). How files are split (whole spec, per detail, per business group) is chosen by Claude based on the request and reported back. If `{template_dir}/testcase.xlsx` exists, Excel is exported using that template.

### 5.4. Review

```text
/aidlc:review review the code just written for article-management/web
```

The report has 3 parts: **Code Review** (issues the AI found), **Domain Review** (a checklist for the dev to self-check), **Architecture Review** (a system-level checklist for the tech lead, or the dev when not using MRs). After fixing, say "review again" → Claude updates that same report and keeps the history of each round. Impact scope analysis is off by default; turn it on with `review_impact_analysis: true` in `aidlc.config.yml`. File names follow the review scope:

| Scope | File name |
|-------|-----------|
| One function | `report-{function-name}-YYMMDD-HHmm.md` |
| Whole detail | `report-full-...` |
| Per `plan.md` | `report-plan-...` |
| Per CR / fix bug | `report-cr-{cr}-...` / `report-fixbug-{bug}-...` |

It is best to review in **a new session**: the session that just wrote the code usually has a hard time seeing its own mistakes.

---

## 6. Perspective — project viewpoint

A perspective is the team's notes on **how to produce** each type of document: where to focus, level of detail, terminology, common mistakes. Claude reads the corresponding file right before drafting that document. No file → skipped.

Besides `retro` (section 6.1), a skill may write to a perspective itself when needed and always tells you what it wrote. Example: `develop` saves the translated EARS keyword set (KHI, PHẢI...) to `spec/requirements.md` so non-English requirement documents use it consistently.

| File in `{perspective_dir}/` | Applies to |
|------------------------------|------------|
| `steering.md` | `overview.md`, `product.md`, `tech.md`, `structure.md` |
| `SRS.md`, `BD.md` | SRS, BD |
| `spec/requirements.md`, `spec/design.md`, `spec/task.md` | requirements, design, tasks |
| `spec/plan.md`, `spec/cr.md`, `spec/fixbug.md` | Quick Flow |
| `testcase.md` | Test cases |
| `review.md` | Review report |

**Priority order on conflict:** your request in the session → the skill's mandatory rules (format, template, gate) → SRS/BD/requirements/steering → perspective → the skill's default guidance.

A perspective is not a source of business requirements: Claude does not add/remove requirements based on a perspective.

Example `docs/perspectives/review.md`:

```markdown
- Prioritize checking authorization on every API that changes data.
- Queries inside loops are always ❌ Required.
- Additional checklist:
  - [ ] Logs do not contain users' phone numbers or emails.
```

### 6.1. Retro — auto-updating perspective

When you correct, criticize or make Claude redo output (documents, code) of an aidlc skill, Claude automatically writes a retro log to `{retro_dir}/{date}-{session}.yml` without asking. Each issue in the log has a cause, a lesson, and a target the lesson should go to:

| Cause | Target |
|-------|--------|
| The project's own way of doing things | The corresponding perspective file |
| The skill lacks guidance, or has guidance but Claude did not follow it | `{retro_dir}/feedback.md` for the plugin owner |
| Only true for that feature, or a wrong requirement | Kept in the log only |

The retro log does **not** change perspectives by itself. To apply it, run:

```text
/aidlc:retro
```

Claude reads the unprocessed issues (`status: new`), updates perspectives, writes feedback (with project data anonymized), then marks them `applied` / `skipped` so they are not scanned again next time. The plugin owner collects `feedback.md` from the projects.

### 6.2. Default viewpoint and readers of each document

Each document is written from one viewpoint, for one group of readers, so they can do one specific job. This table is for lookup; the actual instructions live in each skill's flow. If your project has different readers → write that in the corresponding perspective file.

| Document | Written from the viewpoint of | Primary readers | Secondary readers | What readers use it for | What readers already know |
|----------|-------------------------------|-----------------|-------------------|-------------------------|---------------------------|
| Steering `overview.md`, `tech.md`, `structure.md` | Tech lead / architect describing the current state | Dev | AI agent, tech leads of other projects | Understand the system and conventions to code to the project's standards | A dev new to the project: knows the stack; does not know the project's architecture and conventions |
| Steering `product.md` | BA / PO describing the business | Dev | AI agent, QA | Understand the business and actors before reading specs and writing code | A dev new to the project: knows the stack; does not know the domain |
| SRS | BA on the user's side; the system is a black box | BrSE, customer, leader | QA, designer, dev | BrSE: relay and translate for the customer. Customer: confirm the need and approve. Leader: know the scope to estimate, assign work and control changes | Know the business; not technical; do not know the solution |
| BD | Solution architect; the system at component, processing-flow and data level | BrSE, customer, leader | Dev, QA | BrSE: explain the solution to the customer. Customer: approve the solution. Leader: estimate and assign work to the teams | Have read the SRS; know technology at an overview level; do not know the current code |
| `requirements.md` | BA of one project; describes observable behavior | Dev / AI implementing | QA | Know exactly what to build and the acceptance criteria | Have read steering; do not know the feature's requirements |
| `design.md` | Senior dev of the project | Dev / AI implementing | Tech lead reviewing | Implement to the design; tech lead approves the technical direction | Have read steering and `requirements.md`; know the codebase |
| `tasks.md` | Tech lead assigning work | AI agent / dev executing | — | Do each task in order and know when it is done | Have no context from the drafting session; only steering, `requirements.md`, `design.md` |
| `plan.md` | Dev proposing an approach | Plan approver | AI executing | Approve the approach, then execute it | Know the codebase and the request; do not know the chosen approach |
| `fixbug_*.md` | Dev investigating: symptom → cause → fix | Tech lead reviewing | QA retesting | Approve the fix; QA knows what to retest and the affected area | Know the system; do not know this bug and its cause |
| `cr_*.md` | BA / dev describing the change against the original | CR approver (PM, customer) | Dev, QA | Decide on approval; dev and QA know what changes | Know the original spec; do not know the change |
| Test case | QA designer; acts as an end user | Tester executing | Dev, customer doing acceptance | Follow each step and compare the result pass/fail | Know how to use the application; do not know the code |
| Review report | Per part: reviewer (Code Review), checklist for the dev (Domain Review), system-level hints (Architecture Review) | Dev (Code Review, Domain Review); tech lead, or the dev when not using MRs (Architecture Review) | — | Dev fixes findings and self-checks; the reviewer knows what to look at and decides on the merge | Dev knows the code change; the reviewer knows the system, may not have read the diff |

---

## 7. Automatic behavior (hooks)

The plugin installs 5 hooks, which run in every Claude Code session with the plugin enabled:

| When | What the plugin does |
|------|----------------------|
| Session starts | Loads rules: prefer the AIDLC process, treat steering files as project rules (CLAUDE.md and the project's rules still win on conflict) |
| You send a request, the repo has a steering directory and the session has not read it | Injects the content of `overview.md` and the list of steering files into context, reminding Claude to read steering before analyzing, choosing a solution or coding — even for small changes |
| Claude is about to edit a code file in the repo while the session has not read steering | Blocks that edit (once per session) and lists the steering files to read |
| Claude has just created `details/*/tasks.md` | Reminds Claude to ask you once: do you want to create test cases |
| End of a turn that edited code files | If the change is significant, Claude proposes a review and test cases; small changes are skipped |
| End of a turn that edited code while the whole session has not read steering | Claude writes a violation retro log (without asking), reads steering, re-checks the changes and tells you if anything contradicts steering |
| End of a turn that edited files, in a session that used an aidlc skill | If you just corrected a skill's output, Claude writes a retro log (without asking) — see [section 6.1](#61-retro--auto-updating-perspective) |

Each proposal is asked only once — if you decline, Claude does not bring it up again. The end-of-turn hook costs Claude an extra short processing turn whenever code is edited, or files are edited in a session that used an aidlc skill.

To turn off all automatic behavior: disable the plugin with `/plugin`.

---

## 8. FAQ

**Claude doesn't call the right skill?** Type the command directly (`/aidlc:spec`, ...) or say explicitly "use the aidlc:spec skill".

**Want to stop at a draft without coding yet?** The spec flow and Quick Flow always stop for your approval. Just don't confirm the next step.

**Already have old documents in a different structure?** The plugin only reads/writes using the structure in [section 4](#4-spec-directory-structure). Move old documents into `{specs_dir}/{spec}/...` before using it.

**Steering conflicts with CLAUDE.md?** CLAUDE.md and the project's rules win; the parts of steering that don't conflict still apply.
