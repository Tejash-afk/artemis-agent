# Project planning and task records

Group the agreed requirements into verifiable milestones. For each milestone, identify the criteria it satisfies and the artifacts or observed results that demonstrate acceptance. Create a task for work that can be owned and verified independently. Add explicit dependencies for contracts, shared inputs and integration gates. When work can safely overlap, give each task a clear artifact and write boundary.

## Task file

For a substantial project, the orchestrator maintains `.forge/TASKS.json` as a JSON object with a `tasks` array. Preserve existing project metadata and task IDs when resuming. Record the following for each executable task.

| Field | Contents |
|---|---|
| `id`, `goal`, `role` | Stable unique ID, expected outcome and responsible project-specific specialist or existing role |
| `dependencies`, `status` | Array of prerequisite task IDs, empty for independent work, and current lifecycle status |
| `milestone`, `acceptance_criteria` | Milestone and applicable acceptance criteria or their IDs |
| `write_paths`, `deliverables`, `verification` | Allowed project-relative paths, expected artifacts and the checks used for acceptance |
| `assignment`, `attempts` | Current owner or host agent ID when assigned, and the attempt history with outcomes |
| `evidence`, `blocker` | Artifact locations and observed checks, plus the missing input or permission when blocked |

Record the initial status as `pending`. The orchestrator changes status to `running` when execution starts and to `in_review` when artifacts and a verification handoff are available. Mark `complete` when the orchestrator accepts the results and any required integration or checks have passed. Use `failed` for an unsuccessful attempt and `blocked` when a prerequisite, permission or other required input is unavailable. Keep a reason and any existing evidence when rescheduling a failed or blocked task as `pending`. When reopening accepted work, check which downstream results depend on it and reschedule any that need fresh evidence.

For a [project-specific assignment](project-staffing.md), retain the brief or a project-local pointer to its supporting context in the task record when recovery across sessions matters. Use the inline snapshot below whenever user approval of the brief is required.

Use the included [task validator](../scripts/validate_tasks.py) before scheduling, after changing dependencies and when resuming. It requires Python 3.9 or later and uses only the standard library. Run it with the script path in the skill package and the task-file path in the project.

```text
python -B "<skill-directory>/scripts/validate_tasks.py" "<project-directory>/.forge/TASKS.json"
```

The validator checks the common task fields `id`, `dependencies` and `status`, including duplicate IDs, undefined or duplicate prerequisites and cycles. It accepts roadmap records that carry only the common fields and their own metadata. Check individual briefs, ownership, readiness and evidence as part of scheduling. If Python is unavailable, inspect those fields and trace dependencies with the tools the host provides before assigning work.

## Record approval for an exact brief

Use the project's authorized task file or a separate authorized task file for a read-only target.

1. When an assignment requires user approval, mark `approval_required` as `true` in its task record before presenting it. Store the exact worker instructions inline as `worker_brief` text. Include scoped inputs, permitted operations, versioned contracts and stopping conditions in that text where the standard task fields leave them unspecified. The review snapshot covers the task ID, goal, role, milestone, dependencies, criteria, write paths, deliverables, verification and inline text. Keep unversioned pointers for supporting context.
2. Run `--review-brief` and present its full brief and revision to the user. Once the user approves that revision, record it on the task under `worker_approval` with `revision`, `approved_by`, `approved_at` and `source`. Use the revision that was presented and an identifiable message or decision for the source. If the task changed while approval was pending, treat the new brief as a new proposal.
3. On initial dispatch, resume, reassignment or changes to an existing worker's instructions, check required approvals with `--check-approval` and verify the recorded source in context. Only send the exact checked snapshot for covered work. Record its revision as `assigned_brief_revision` alongside the host agent ID after dispatch or after sending approved revised instructions. If the brief changes, retain the prior approved snapshot and approval source in the task history while it is still assigned, remove the current approval and request fresh approval. Keep `approval_required` set. A missing or stale approval blocks the affected assignment while independent authorized work can proceed.

```text
python -B "<skill-directory>/scripts/validate_tasks.py" "<project-directory>/.forge/TASKS.json" --review-brief TASK_ID
python -B "<skill-directory>/scripts/validate_tasks.py" "<project-directory>/.forge/TASKS.json" --check-approval TASK_ID
```

The revision is a SHA-256 digest of the review snapshot. Editing task status, assignment or evidence leaves it valid. The approval check exits with an error when a brief, approval record or matching revision is missing. It checks the revision and the presence of a recorded source. Verify the actual approval with the user or its trusted message before relying on it. If Python is unavailable, compare all reviewed fields with the exact approved snapshot using the available tools. Keep the assignment pending if you cannot establish a match.
