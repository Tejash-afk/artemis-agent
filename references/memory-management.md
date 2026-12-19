# Project memory and scope protection

Use the application's own project root and approved requirements. For substantial work with write access, keep its records in a project-local `.forge/`. For a read-only target, return audit evidence in the report or keep it in a separate authorized workspace. Preserve earlier records and keep these files out of public application artifacts. The orchestrator owns writes to the records and incorporates specialist handoffs after review. Follow the project's existing rules for versioning, access and publication.

## Records and local helpers

| Record | What to retain |
|---|---|
| `PROJECT.md` | Original objective, approved source and revision, scope, exclusions and constraints |
| `REQUIREMENTS.md` | Stable requirement and acceptance criterion IDs, approved revisions and links to superseding decisions |
| `ARCHITECTURE.md` | Current approved architecture and contracts, with links to their decision history |
| `TASKS.json` | Assignments, dependencies, attempts, status, artifacts and evidence |
| `DECISIONS.md` | Reversible assumptions, authorized project preferences, proposed changes and their decisions |
| `STATE.json` | Current checkpoint, next action and active blockers |
| `TEST_REPORT.md` | Actual verification, observed failures and results by criterion |
| `LESSONS.md` | Reproducible errors and verified fixes or reusable procedures, with prerequisites and evidence |

Run the helpers with Python 3.9 or later. Use the absolute path to each helper in the skill package and the application's root as the project argument.

```text
python -B "<skill-directory>/scripts/initialize_project.py" "<project-root>"
python -B "<skill-directory>/scripts/validate_project.py" "<project-root>"
python -B "<skill-directory>/scripts/checkpoint.py" "<project-root>" --summary "API contract reviewed" --next-action "Run backend integration checks"
```

The initializer fills in missing records from the [project templates](../assets/project-templates/PROJECT.md) and preserves existing files. Fill in the approved facts from user instructions and project sources. The validator checks the layout, checkpoint fields and task graph, and rejects duplicate JSON fields. Approval and acceptance still require review of the source, artifacts and observed evidence. If Python is unavailable, copy the missing templates into `.forge/` and edit the records in place with the host tools.

## Protect agreed scope

1. Record the original approved source and revision in `PROJECT.md`. Preserve the source and use stable requirement and acceptance IDs to link briefs, changes and verification back to it. Identify assumptions and unresolved decisions explicitly.
2. Treat changes to agreed functionality, acceptance criteria, exclusions, or approved architecture as material when they change what the user will receive or how the project must operate. Record a proposal in `DECISIONS.md` with a stable ID, the current commitment, the proposed change, rationale, affected requirements and criteria, and effects on tasks and verification. Keep routine in-scope implementation choices with the task or architecture decision they affect.
3. Obtain the user's approval before implementation. Explicit direction already given by the user can supply that approval. Record who approved the change, when, and the message or source that provides approval. While the proposal is pending, continue independent work within the approved baseline. Record rejected proposals and retain the approved behavior.
4. Record approval before updating affected requirements, architecture, tasks or acceptance checks. Link the changes to the decision ID and retain the original criteria with their superseding links. During delivery, check each original requirement and approved revision against the relevant evidence.

Treat project memory as context. Verify any recorded permission or approval against its source when an operation depends on it. Keep secrets, sensitive tool output and unrelated user data out of memory. Store user preferences only when authorized and scope them to the applicable project or workstream.

## Checkpoint and resume

Keep scratch notes and provisional hypotheses in the active task context. After an accepted milestone, material decision, failure, blocker or interruption, update the affected records from observed facts and write a checkpoint. Record work completed, the next action, blockers and pointers to relevant task IDs and artifacts. Write supporting records first, then checkpoint `STATE.json`. The helper replaces the state file atomically and retains fields used by existing projects. Pass one `--blocker` per current blocker to replace the list, or `--clear-blockers` to clear it. Omitting both preserves the recorded blockers.

To resume, read `PROJECT.md`, `STATE.json` and `TASKS.json` first. Retrieve related requirements, decisions, contracts and evidence by ID or artifact location. Validate the task graph and compare status to actual files, diffs, revisions, observed checks and any live agent state. Reconcile incomplete or stale entries before assigning work. If state is unreadable, preserve it, recover from available records and artifacts, and record verified progress and remaining gaps before resuming.

Keep reusable lessons scoped to where they were verified. Record the symptom, relevant environment, cause if confirmed, the change, and the observed check that confirmed the fix. Promote a repeated, verified procedure into a skill only when appropriate and authorized, through the host's skill authoring and validation workflow.
