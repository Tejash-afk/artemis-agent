# Project staffing

Before spawning workers, identify what can be owned, handed off and verified independently. Keep tightly coupled work or a small change with the orchestrator. Draft straightforward worker briefs directly. If the user asks for a planner or a substantial project has several plausible ways to divide the work, use one read-only **Project Staffing Planner** subagent when authorized and useful within the budget. When live delegation is unavailable, use the planner instructions directly and record that the work ran sequentially.

## Project Staffing Planner

The orchestrator gives the planner the agreed outcome and criterion IDs, in-scope repository paths and entry points, known interfaces and constraints, existing task assignments, and the real agent, time and permission limits. Share a concise project map or grant scoped read-only inspection. The planner returns a proposal to the orchestrator. It performs analysis and produces briefs within that assignment.

1. Trace the requirements to the actual components, contracts and checks. Flag an unknown interface or owner as an open question for the orchestrator. Use the available evidence when naming files and boundaries.
2. Identify assignments that benefit from specialized context, parallel execution or independent verification. Combine closely related work and reuse an existing worker when practical. Compare the handoff cost with the expected benefit. Return an empty worker list when the orchestrator can do the work more efficiently.
3. Give each proposed worker a project-specific name and a concrete outcome, such as **CSV Import and Validation** for a project with an import pipeline. Reuse an existing role file when it supplies relevant guidance. Tailor the worker's prompt to the actual component, user behavior, contracts and tools needed for this task.
4. Return the work the orchestrator can handle directly, the proposed workers, their dependency order and the reason each worker is worth spawning. For each worker, produce a [task brief](collaboration.md#task-brief) with its task or criterion IDs, scoped inputs and write paths, dependency artifacts, deliverables, checks and stopping conditions. Mark inspection and independent review assignments read-only unless a specific test artifact requires a write.

## Approve, run and revise the plan

The orchestrator checks the proposal against the approved scope, skills needed, task graph, available capacity and file ownership. Each independently scheduled write path needs one active owner. Preserve independent review where required. If the user asks to approve the plan, [present and record approval for each exact brief revision](project-planning.md#record-approval-for-an-exact-brief) before starting the covered work or launching the proposed workers. Register accepted briefs in the existing task records when durable records are appropriate.

Once planning finishes, make its agent slot available for execution. The orchestrator launches approved workers through the host when their tasks are ready. It gives each worker only its approved brief, relevant role guidance and necessary context. Proposed briefs convey context and boundaries. The orchestrator and host determine actual permissions, tool access and further delegation.

On resume or a change in requirements, reuse accepted briefs and active workers where their scope still fits and any required approval matches the brief revision. Revise affected briefs when new evidence changes the dependency or write boundary. Obtain fresh approval for a changed brief before sending it to a worker. Keep project-specific briefs within the active project and use its task history for recovery.
