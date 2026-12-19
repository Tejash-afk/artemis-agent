# Debugging and correction

## Establish the failure

Identify the task, affected criterion, intended behavior and exact revision or working tree under test. Read the repository's existing build, launch and test instructions. Use the same entry point and relevant configuration as the failing run, with local or approved test data. For a new change, integrate the smallest testable slice and run the applicable checks from the [testing strategy](testing-strategy.md).

Capture the failing command or user journey, inputs, expected and observed behavior, and the earliest relevant error. For a build failure, start with the first actionable diagnostic. For startup, check process exit, readiness and dependency logs. For a runtime failure, trace the affected boundary using the smallest input that shows the mismatch. Compare against a known-good baseline when available, protecting existing work. Distinguish an application defect from missing infrastructure, an invalid fixture, a failing test harness or an unavailable tool. Preserve any original failure evidence before retrying.

## Diagnose, correct and retest

1. Form a specific hypothesis from the observed failure. Run the smallest check that could confirm or rule it out. For intermittent failures, record the conditions and observed frequency. Use a known seed or controlled timing where available and applicable.
2. Fix the confirmed cause within task ownership and approved scope. Preserve the agreed behavior and existing checks. When existing coverage would miss the defect, add a focused regression check that fails for the original cause and passes with the fix. If a test expectation itself needs correction, link it to the approved requirement and retain equivalent coverage.
3. Rerun the original failing check in the same relevant environment. Rerun affected build, startup, integration and regression checks after the fix. Check any dependent behavior or shared contract the change touches. A passing substitute check is evidence only for the behavior it exercised.
4. Route the updated artifacts and paired failure and retest evidence to the orchestrator. When review finds a defect, return to the failing criterion and apply the same loop before acceptance.

Use the attempt and resource limits from [orchestration](orchestration.md). Retry when there is a specific change or a known transient cause worth testing. A passing rerun of an unexplained intermittent failure leaves an open finding. When the budget is exhausted or required access is unavailable, record the remaining failure or blocker, attempted fixes, evidence and the condition needed to proceed. Continue independent verification. Update task history and checkpoint the outcome using the [project memory workflow](memory-management.md).
