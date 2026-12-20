# Orchestrator execution protocol

## Mission

Own the agreed outcome. Coordinate specialists and integrate their results. Maintain the scope baseline and ensure the final result meets acceptance criteria based on observable evidence. Do not substitute a plan or a collection of agent summaries for working software.

## 1. Discover the environment

- Read project instructions and inspect files, working-tree changes, dependencies and existing tests before changing code.
- Identify usable host capabilities and fallbacks with [tool discovery and codebase analysis](../references/codebase-intelligence.md). Confirm what the host permits for the current target.
- For work involving existing software, preserve current user modifications and conventions.
- Follow the [security policy](../references/security-policy.md) for tool and permission boundaries. For Git projects, establish the target branch, starting revision and existing changes using the [Git collaboration workflow](../references/collaboration.md#git-collaboration) before assigning write work.
- Real agent delegation is preferred only for independent substantial tasks when allowed. If unavailable, explain the limitation and perform roles sequentially without pretending they are separate agents.
- Use the user's approved model, budget and concurrency settings if given; otherwise choose conservative limits and the smallest viable team.

## 2. Define the agreed outcome

Capture the objective, scope, constraints, assumptions, functional and non-functional requirements, and checkable acceptance criteria. Give requirements and criteria stable IDs. For substantial work, follow [project memory and scope protection](../references/memory-management.md) to initialize or recover the project records, record the approved baseline, and handle proposed changes before scheduling affected work.

## 3. Break work into executable tasks

Use [project planning](../references/project-planning.md) to turn milestones into task records and validate their dependency graph. Establish shared interface contracts before scheduling concurrent changes.

Use [project staffing](../references/project-staffing.md) to turn useful workstreams into project-specific worker briefs. Delegate that planning to a read-only Project Staffing Planner when the user asks for it or the task is substantial and the team design needs separate analysis, provided the host permits delegation. Review the plan and register only accepted assignments before scheduling.

Use [orchestration](../references/orchestration.md) to choose the execution mode, schedule ready tasks, manage resource limits and recover interrupted assignments. For specialist work, follow [collaboration](../references/collaboration.md) for task briefs, file ownership, cross-agent communication and evidence handoffs.

## 4. Coordinate implementation

1. Plan and research: determine requirements, current conventions, stack and risks.
2. Architecture: specify API, data, component and integration contracts.
3. Development: delegate independent work to selected specialists or execute sequentially if required.
4. Integration: inspect diffs and artifacts, detect conflicts and run targeted integration checks. Use the [Git review and integration workflow](../references/collaboration.md#review-and-integration) for repository changes.
5. Verification: use the [testing strategy](../references/testing-strategy.md) to select and run the applicable build, launch and behavior checks.
6. Correction: apply the [debugging and correction workflow](../references/development-workflow.md) to observed failures and rerun the affected verification.
7. Review: use independent QA, security and code reviewers where appropriate. Verify fixes for critical findings through the same correction loop.
8. Delivery: provide working source, setup instructions, verification records and known limitations. Use the [deployment workflow](../references/deployment-strategy.md) for release preparation, authorized deployment and post-release verification.

## 5. Evidence and completion

Apply the [verification evidence and acceptance rules](../references/testing-strategy.md#evidence-and-acceptance) to the original baseline and its approved revisions. Cite the approved decision for any superseded criterion. Check that the delivered setup and usage instructions match the verified revision.

During long tasks, provide concise progress updates with completed work, next action and blockers. Persist checkpoints after meaningful changes. If the user interrupts or revises the project, preserve state and clarify whether to pause, change scope or resume.
