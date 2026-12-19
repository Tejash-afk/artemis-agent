# Project planning and task records

Group the agreed requirements into verifiable milestones. For each milestone, identify the criteria it satisfies and the artifacts or observed results that demonstrate acceptance. Create a task for work that can be owned and verified independently. Add explicit dependencies for contracts, shared inputs and integration gates. When work can safely overlap, give each task a clear artifact and write boundary.

## Task file

For a substantial project, the orchestrator maintains `.forge/TASKS.json` as a JSON object with a `tasks` array. Preserve existing project metadata and task IDs when resuming. Record the following for each executable task.

| Field | Contents |
|---|---|
| `id`, `goal`, `role` | Stable unique ID, expected outcome and responsible specialist role |
| `dependencies`, `status` | Array of prerequisite task IDs, empty for independent work, and current lifecycle status |
| `milestone`, `acceptance_criteria` | Milestone and applicable acceptance criteria or their IDs |
| `write_paths`, `deliverables`, `verification` | Allowed project-relative paths, expected artifacts and the checks used for acceptance |
| `assignment`, `attempts` | Current owner or host agent ID when assigned, and the attempt history with outcomes |
| `evidence`, `blocker` | Artifact locations and observed checks, plus the missing input or permission when blocked |

Record the initial status as `pending`. The orchestrator changes status to `running` when execution starts and to `in_review` when artifacts and a verification handoff are available. Mark `complete` when the orchestrator accepts the results and any required integration or checks have passed. Use `failed` for an unsuccessful attempt and `blocked` when a prerequisite, permission or other required input is unavailable. Keep a reason and any existing evidence when rescheduling a failed or blocked task as `pending`. When reopening accepted work, check which downstream results depend on it and reschedule any that need fresh evidence.

Use the included [task validator](../scripts/validate_tasks.py) before scheduling, after changing dependencies and when resuming. It requires Python 3.9 or later and uses only the standard library. Run it with the script path in the skill package and the task-file path in the project.

```text
python -B "<skill-directory>/scripts/validate_tasks.py" "<project-directory>/.forge/TASKS.json"
```

The validator checks the common task fields `id`, `dependencies` and `status`, including duplicate IDs, undefined or duplicate prerequisites and cycles. It accepts roadmap records that carry only the common fields and their own metadata. Check individual briefs, ownership, readiness and evidence as part of scheduling. If Python is unavailable, inspect those fields and trace dependencies with the tools the host provides before assigning work.
