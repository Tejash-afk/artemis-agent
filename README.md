# Artemis Agent

Artemis Agent is a Codex skill for building, improving, debugging, auditing, refactoring, testing, deploying, and resuming software projects. It turns agreed requirements into tasks with acceptance criteria, keeps project decisions and progress across sessions, and records which checks actually ran before delivery.

## Install in Codex

With Git and Codex installed, clone the skill into your personal skills directory. This command works in PowerShell, Bash, and Zsh.

```sh
git clone https://github.com/Tejash-afk/artemis-agent.git "$HOME/.agents/skills/artmis-agent"
```

To install it for a single project instead, run `git clone https://github.com/Tejash-afk/artemis-agent.git .agents/skills/artmis-agent` from that project's root. The GitHub repository is named `artemis-agent`. The installed skill is named `artmis-agent`.

Open the project you want to work on in Codex. In the CLI or IDE extension, type `$` and select `artmis-agent`. If the skill does not appear after installation, restart Codex. [Codex skill documentation](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills)

## Use the skill

Tell Codex what you want to accomplish, which constraints apply, and how to verify the result.

```text
$artmis-agent Debug the failing checkout flow. Reproduce the failure using
the local test data, fix the confirmed cause, and rerun the checkout and
payment integration checks. Record the commands and results.
```

```text
$artmis-agent Resume this project from .forge/. Compare the recorded progress
with the current files and test results, then continue the next ready task.
```

The [orchestrator](agents/orchestrator.md) owns scope, task dependencies, integration, and final acceptance. For work that benefits from specialists, it uses the [role instructions](agents/) to assign independent tasks when delegation is available and permitted. It can handle the work directly when delegation is unavailable. Delivery reports identify what passed, what failed, and what remains blocked.

### Plan and approve worker briefs

For work with several independent assignments, ask for a staffing plan with project-specific workers, their responsibilities, dependencies, and verification steps. You can ask to approve each brief before the orchestrator dispatches it.

```text
$artmis-agent Plan the staffing for this CSV import. Show each worker's
scope, write paths, and checks, and wait for my approval before starting.
```

When an assignment requires approval, the orchestrator presents the exact brief and its revision, then records the approval source in `.forge/TASKS.json`. It checks the approval before dispatching, resuming, or reassigning the work. Changes to the brief or its write paths require fresh approval. Updates to task status or test evidence leave the revision valid. See the [staffing workflow](references/project-staffing.md) and [brief approval workflow](references/project-planning.md#record-approval-for-an-exact-brief).

## Project records

For substantial work, the skill keeps records in `.forge/` at the root of the application it is working on. Those records let a later session verify what has already been done before continuing.

| Records | What they capture |
| --- | --- |
| `PROJECT.md`, `REQUIREMENTS.md` | Approved scope, constraints, requirements, and acceptance criteria |
| `ARCHITECTURE.md`, `DECISIONS.md` | Architecture, contracts, and decision history |
| `TASKS.json`, `STATE.json` | Tasks, dependencies, status, checkpoint, next action, and blockers |
| `TEST_REPORT.md`, `LESSONS.md` | Test evidence and reproducible lessons |

### Manage records manually

The optional helpers use Python 3.9 or later and the standard library. Run these commands from the skill checkout, replacing `path/to/project` with the path to an existing application directory.

```sh
python -B scripts/initialize_project.py "path/to/project"
python -B scripts/checkpoint.py "path/to/project" --summary "API contract reviewed" --next-action "Run integration checks"
python -B scripts/validate_project.py "path/to/project"
python -B scripts/validate_tasks.py "path/to/project/.forge/TASKS.json"
```

The initializer creates missing records and preserves existing ones. The validators check record structure and task dependencies. Run the application's own build and tests to verify behavior. See the [project memory workflow](references/memory-management.md) for checkpointing and resuming.

Use `--review-brief` to print a brief and its revision. Use `--check-approval` to check that the task has a recorded approval with a matching revision and a source. The orchestrator also verifies that the source records the user's approval. Replace `TASK_ID` with the task ID in `TASKS.json`.

```sh
python -B scripts/validate_tasks.py "path/to/project/.forge/TASKS.json" --review-brief TASK_ID
python -B scripts/validate_tasks.py "path/to/project/.forge/TASKS.json" --check-approval TASK_ID
```

## Run the skill's tests

```sh
python -B -m unittest discover -s tests -v
```

## Repository layout

| Path | Contents |
| --- | --- |
| [`SKILL.md`](SKILL.md) | Skill entry point, operating modes, and completion criteria |
| [`agents/`](agents/) | Orchestrator and specialist role instructions |
| [`references/`](references/) | Workflows for planning, collaboration, debugging, testing, security, and deployment |
| [`assets/project-templates/`](assets/project-templates/) | Templates for `.forge/` records |
| [`scripts/`](scripts/) | Project initialization, checkpointing, and validation helpers |
| [`tests/`](tests/) | Worker brief and approval CLI tests |

## License

Artemis Agent is released under the MIT License. See [LICENSE](LICENSE).
