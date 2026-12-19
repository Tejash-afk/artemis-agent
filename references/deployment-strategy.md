# Deployment workflow

## Confirm the target and operation

Identify the approved repository, project or account, environment, region where relevant, and release mechanism. Establish which operation is authorized, such as preparing artifacts, creating a preview, deploying to staging, or moving production traffic. Check the active target before a mutation, including any defaults implied by project configuration, Git integration or CI triggers. Production changes and irreversible operations require the applicable user and host authorization. Use existing project workflows and protected environments where available.

If access or a required decision is missing, keep the affected operation pending and finish the preparation and local verification you can perform. Report the exact unavailable action and prerequisite. A local build, successful dry run or published artifact is evidence of that step. Confirm the running revision separately in the intended environment.

## Prepare a release

1. Select the reviewed source revision. Build with the project's recorded runtime and dependencies, using its build and test procedures. Record the immutable artifact reference or the provider deployment ID and source revision. Reuse the verified artifact across stages when the platform supports it. When the provider rebuilds per target, record the resulting deployment and verify that target's build and runtime.
2. Identify required configuration by name, purpose and source. Use environment-scoped secret references and confirm presence through the authorized mechanism without exposing values. Review build context, permissions and output exposure. For Docker builds that need credentials, use the build system's supported secret mounts for those steps. [Docker build secrets](https://docs.docker.com/build/building/secrets/)
3. Record the startup and smoke checks, success thresholds, observation window, expected release identity and last known-good release. For changes to state or schema, plan compatible migration order, backups or recovery where applicable, and validation of existing data. Confirm that the previous application can read the resulting schema and data before treating an application rollback as safe.
4. Prepare release instructions with target, source revision, artifact reference, configuration names, migration steps, check commands, rollback trigger, fallback release and owner. Capture required reviews and approvals. Use the [testing strategy](testing-strategy.md#evidence-and-acceptance) to record what ran.

## Deploy and verify

1. Start with an authorized preview or staging environment when available. Use approved test configuration and data. Run the planned migration and deployment operations in the agreed order. Before retrying a timed-out or interrupted mutation, check the provider or service state to determine whether the previous request took effect.
2. Confirm the rollout reports success and that the target serves the intended release. Check readiness, then run critical smoke journeys against that environment. Check relevant logs, errors, dependencies and data behavior for the stated observation window. A running process or one successful endpoint is evidence only of the check it satisfied.
3. Promote through the approved release mechanism if checks pass and the next environment is authorized. Repeat target checks after promotion. Record the deployment ID or revision, environment, observed status, checks and any blocker in the project evidence and [checkpoint](memory-management.md#checkpoint-and-resume).

## Recover a failed release

Pause promotion when a required check fails or the rollout state is uncertain. Record the failed check, live revision, affected target and migration state. If the approved recovery plan permits it, restore the known-good revision or revert traffic through the supported mechanism. For a provider that supports deployment rollback, confirm which resources and environment settings its rollback covers. [Vercel Instant Rollback documentation](https://vercel.com/docs/instant-rollback)

Handle persistent data recovery separately according to the approved plan. If the prior revision is incompatible with the changed data, stop and arrange an authorized forward fix or restore with its data impact understood. After recovery, verify the active revision, readiness, critical journeys and affected records. Report the observed state of the failed release, recovery action and recovered environment.
