# Specialist collaboration

## Task brief

Read the specialist's role file and give the worker a brief that can be executed using the context it receives:

- Task ID, goal, acceptance criteria and relevant constraints.
- Prerequisite outputs and versions, shared contracts, relevant file locations and the specific write paths it owns.
- Permitted operations, expected artifacts, verification method and the applicable time, execution or retry limit.
- Handoff fields and the path to this protocol when the worker needs to coordinate with other agents.

Share the relevant decisions and artifact locations through the approved project record or host messaging. Keep secrets and unrelated material out of the brief and shared records. Note which revision of a contract or artifact the worker should use when concurrent work could change it.

## Coordination

Give each write path one active owner. Use the Git workflow below for isolated repository changes. Sequence work that cannot be isolated. A worker that needs to edit outside its assignment or change a shared contract brings the request to the orchestrator before making the change.

Use host agent messaging when supported to clarify interfaces and exchange artifact locations. Include the task IDs, affected contract or file, and the decision or action required. If direct communication is unavailable, relay the handoff through the orchestrator. The orchestrator records cross-task decisions, resolves conflicting proposals, approves assignment changes and alerts affected owners. Workers report blockers or emerging conflicts as soon as they can identify the affected task.

## Handoff and acceptance

Return the task ID and proposed status, files or artifacts with locations, checks actually run with observed results, and evidence against each criterion. Include partial results, unverified criteria, known blockers and any actions needed from another owner. For changes, identify the revision or workspace location that contains the artifact.

The orchestrator checks the artifact against the brief, makes required integration checks and updates the task record. A returned success status is a proposal until that review. When a fix is needed, give the assigned worker the rejected criterion, reproducible evidence and the checks to rerun.

## Git collaboration

Verify the repository root and intended integration branch. Record the starting commit and inspect `git status --short --branch`, the staged and unstaged diffs, and the worktree list before editing. Identify pre-existing user changes, including untracked files and any in-progress merge or rebase. Keep existing work in place. If an assignment needs uncommitted user work, coordinate its use with the owner and reconcile it before you start from a committed base that lacks it.

For parallel write tasks, assign each task a branch and a separate checkout rooted at a reviewed base revision. Name the branch and worktree using repository conventions and record the task ID, owner, write paths, path and base commit in the task record. A branch alone gives no separate filesystem when workers share the same checkout. Linked worktrees share repository metadata, so reserve repository-wide settings and integration actions for the orchestrator or designated integrator. If Git, an appropriate base or writable isolation is unavailable, preserve existing work and sequence writes, coordination and review. [Git worktree documentation](https://git-scm.com/docs/git-worktree)

With an authorized worktree path and a new task branch, use `git worktree add -b <task-branch> <worktree-path> <base-commit>`. Verify the resulting branch and path with `git worktree list --porcelain`. Use project conventions for commits. Stage only reviewed, owned paths and inspect the staged changes before committing. Record commit IDs and verification evidence in the handoff. Keep local checkpoints and remote publication within the applicable permissions.

## Review and integration

1. Compare the submitted tip to its recorded base. Inspect the changed paths, diff and candidate revision, and use `git diff --check <base-commit>...<task-tip>` to detect whitespace errors and leftover conflict markers introduced by the changes. Verify that the code and artifact match the brief. Apply the [security review](security-policy.md#review-and-evidence) before integration where relevant.
2. Verify the current integration tip. Integrate reviewed changes in an assigned clean checkout using the repository's merge strategy. Coordinate only one integration writer. If a conflict appears, inspect the unmerged paths, compare both intentions to the approved requirements and involve affected owners when needed. Keep partial integration isolated. Abort an integration you started if you cannot resolve it safely, after preserving any resolution work you need.
3. Review the combined diff and rerun affected checks on the integrated revision. Record the resulting revision, conflict decisions and observed evidence. Follow the repository's review and branch rules and obtain any required permission before creating or merging a remote change or pushing to a shared branch.

## Checkpoints and rollback

Record the reviewed pre-integration revision, task tip and resulting revision alongside the [project checkpoint](memory-management.md#checkpoint-and-resume). When a committed change needs to be undone, use a reviewed revert on a clean checkout under the repository's policy. Confirm the exact commit and impact on dependent changes. A merge revert requires a deliberate parent choice and review of its effect on later integrations. Verify the reverted revision and keep the decision with the task. Obtain authorization for history rewrites or actions that would discard work. [Git revert documentation](https://git-scm.com/docs/git-revert)

After integration or handoff, check that an assigned worktree is clean, its result is reachable and nobody still needs it. Remove only an authorized worktree you own using `git worktree remove <worktree-path>` without force. Retain worktrees with pending work so their owner can review or resume them.
