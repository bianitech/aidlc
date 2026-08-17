# Handling Spec-Reality Divergence / Blocked Tasks

## 1. When spec diverges from reality during implementation

Apply based on the degree of divergence. In all cases, record in the "Notes / Deviations" table of `tasks.md` (see `templates/tasks.md`) using the format `[YYYY-MM-DD] [TASK-X.Y] [DEVIATION / ISSUE / QUESTION]: [Description]`.

- **Minor divergence** (does not change acceptance criteria): agent self-adjusts the implementation approach to match reality, records 1 line of type `DEVIATION` in Notes/Deviations with a brief reason, then continues to the next task — no need to stop and ask.
- **Major divergence** (assumption in `design.md` is wrong — API doesn't exist, schema differs from description, component doesn't work as designed): stop, do not self-redesign or guess alternative solutions. Record 1 line of type `ISSUE` in Notes/Deviations, notify the user, and propose returning to `design.md` phase to update before continuing `tasks.md`.
- **Requirements not feasible** (acceptance criteria cannot be met with current technical/steering constraints): stop, do not self-lower standards or skip criteria. Record 1 line of type `QUESTION` in Notes/Deviations, notify the user to confirm adjustments to `requirements.md` before continuing.

## 2. When a task is blocked by dependency

- **Missing prerequisite task due to incorrect ordering** (current task needs results from a task not yet done, due to misordered task list): do the prerequisite task first, record 1 line of type `DEVIATION` in Notes/Deviations explaining the reason for reordering, then update the order for similar remaining tasks in the task list.
- **Task too large, partially blocked** (part of a subtask depends on a condition not yet ready, the rest can be done immediately): split the current task into smaller subtasks following the rule "each subtask does only 1 thing" (see `templates/tasks.md`), do the unblocked part first, record 1 line of type `DEVIATION` describing the task split.
- **Depends on an undecided matter** (task needs a design decision that `design.md` hasn't clarified or hasn't been approved): stop, record 1 line of type `QUESTION` in Notes/Deviations, ask the user — do not guess or make new design decisions outside the scope of the approved `design.md`.

## 3. When a task requires violating steering

If implementing the spec correctly would break steering on naming, stack, folder/layer, security, or coding standards: **stop immediately**, do not self-adjust steering. Record 1 line of type `QUESTION` in Notes/Deviations describing the specific conflict (what the spec says, what steering says), then ask the user to confirm the resolution direction — either update the spec, update steering, or accept an intentional exception.
