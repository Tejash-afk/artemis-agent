# Testing and verification

## Select checks from the acceptance criteria

Map each applicable criterion to an observable assertion, its test level and the prerequisites for executing it. Use the repository's existing scripts, CI commands, fixtures and test runners when suitable. Use automation for repeatable assertions and targeted manual checks for behavior that requires observation. Start with fast checks near the changed code, then run the applicable integration checks and critical journeys on the integrated result. Include representative success, error, boundary and regression cases. Run broader checks when shared code, data or interfaces are affected.

| Check | Evidence to collect when applicable |
|---|---|
| Build and startup | Run the project build and start the actual entry point with authorized test configuration. Wait for observable readiness, verify an application response and record startup errors. Shut down processes started for the check. |
| Unit and regression | Exercise changed logic and boundaries with assertions. Include a focused check for each repaired behavior that existing coverage would miss. |
| Integration and API | Exercise the real component boundary with test services or fixtures. Assert response status, data, relevant error handling and expected side effects. Identify which dependencies were substituted. |
| Database | Use disposable or authorized test data. Verify applicable schema changes on representative existing data, plus constraints, persistence and transaction behavior. Confirm affected data remains usable after the change. |
| End-to-end and browser | Run the application and exercise critical user journeys through the normal interface using available browser automation. Assert visible outcomes, state changes and applicable error states. Inspect the rendered interface at relevant viewport sizes for layout, clipping and readability. Capture evidence where useful and permitted. |
| Security-sensitive behavior | Verify applicable approved authorization and data-handling requirements using normal functional assertions, such as ensuring an account without the required role is denied an action. Record the exercised environment and limitations. |
| Performance | When a requirement or material risk warrants it, run a bounded representative workload, record workload and environment, and compare the observed metric to the agreed target or baseline. |

Use bounded waits with readiness signals for startup and asynchronous checks. Keep test configuration and data isolated when checks run concurrently. If a required tool or environment is unavailable, run relevant checks the host supports and record the corresponding gaps. For example, an API result can support a service criterion while browser rendering remains unverified.

## Evidence and acceptance

Record substantial work in the project's `.forge/TEST_REPORT.md` using the [verification template](../assets/project-templates/TEST_REPORT.md). Identify the criterion, task, checked revision or artifact, relevant environment, exact command or manual steps, expected outcome, observed result and any evidence location. For automated runs, include the exit status and relevant counts or errors. Record the first failure and subsequent retest as distinct observations. Redact secrets and sensitive data before storing evidence.

| Status | Use when |
|---|---|
| Passed | The executed check produced the expected result for the stated criterion and revision. |
| Failed | The executed check observed a mismatch or error. Link the failure to the [correction workflow](development-workflow.md). |
| Blocked | A prerequisite prevented the required check from running or reaching a valid result. Name the missing dependency, permission or capability and the check still needed. |
| Not applicable | The approved requirement or change has no relevant behavior at this test level. State the reason. |

Before accepting delivery, inspect evidence from the integrated changes for each applicable criterion, including applicable build, readiness, critical journeys and component or data checks. Recheck earlier passes invalidated by subsequent edits. Critical defects and required checks without passing evidence keep the affected criteria open. Report the actual coverage, unresolved failures and blockers.
