# Scheduling and delegation

## Choose how work runs

Discover the host's supported agent operations and effective permissions. Spawn specialists as ready tasks justify them, within the user's and host's delegation and concurrency limits. Delegate substantial work that benefits from specialization or independent review. For a small task, the orchestrator can execute it directly. If live delegation is unavailable or disallowed, disclose that and perform the necessary roles sequentially. Record whether work was delegated or performed by the orchestrator.

For a workstream with several related tasks, the orchestrator may assign a specialist lead to coordinate its handoffs. Any proposed child task comes back to the orchestrator for registration, ownership and budget. Use hierarchical spawning only when the host supports it, the user and host allow it, and the orchestrator explicitly reserves capacity and scope for that worker. Otherwise the orchestrator assigns the work directly. All levels share the same task graph and resource limits.

Before launching agents, account for the remaining concurrency, time, execution and token budgets where the host exposes them. Use the configured model when the user or host specifies one and the host supports it. Choose the smallest useful team and record per-task stopping conditions. When metering is unavailable, bound the work using controls the host supports, such as the number of assignments, verification rounds and retries. Release capacity after an agent finishes or is stopped.

## Run the queue

1. Validate the task graph and identify pending tasks whose prerequisites are all complete. Share those prerequisite artifacts and their accepted revisions in the task brief.
2. Check [required worker approvals](project-planning.md#record-approval-for-an-exact-brief) before scheduling or sending a brief. Run ready work in parallel when file ownership, interface contracts and execution environments permit it. Sequence tasks with shared write paths, volatile inputs or an environment they cannot safely share. Keep integration and acceptance checks downstream of the work they validate.
3. Check status using host events or a bounded wait. Record the host agent ID and execution mode when assigning a task. Review actual artifacts and test evidence before accepting results. Make accepted artifacts discoverable and reevaluate the queue when a task completes, needs repair or is blocked.
4. Use the available agent controls to stop or redirect work when an assignment becomes stale, exceeds its budget or conflicts with another task. Keep unrelated ready work moving while a task awaits recovery.

## Recover a task or resume a run

Use the [project memory workflow](memory-management.md#checkpoint-and-resume) to persist assignments, artifact locations, evidence and blockers. On resume, compare the task record to the workspace and any visible live agent state. For required user approvals, recheck the exact brief before giving new instructions or starting a replacement worker. If a revision is pending approval, observe an active worker only within its verified, previously approved brief. Pause affected work if the active scope cannot be verified. If execution has stopped, inspect partial output against the brief and preserve useful work. If ownership is uncertain, resolve it or isolate future edits before assigning another writer. Treat an unverified result as unfinished and review the current artifact before rerunning completed steps.

For a failed attempt, record the observed error, what changed and the best available evidence. If a retry can address a specific cause within budget, narrow the brief and reuse the current owner or explicitly reassign it with the prior artifacts and remaining checks. Close or revoke the prior write assignment before handing those paths to another agent. When retries are exhausted, record the failure and what would enable progress. Identify missing permissions or inputs as blockers and carry their effect to dependent work. Stop only the affected work when independent tasks can still proceed. Continuing outside the current session requires host support.
