# Tool discovery and codebase analysis

## Discover capabilities for the task

Inspect the host's exposed tool catalog, available role delegation and workspace permissions. Identify the repository's build, test and deployment entry points from its instructions, manifests, lockfiles and CI configuration. Confirm the working directory and installed versions relevant to the task. Use a scoped read or version check to establish availability when needed. A tool appearing in search results or on PATH establishes discovery. Record target access and permission to act from the host and user.

| Need | Preferred capability and fallback |
|---|---|
| Files and shell | Use host read, search and patch tools. For commands, use the supported shell with the project root and bounded execution. If writes are restricted, perform authorized inspection and identify blocked edits. |
| Version control | Use local Git for workspace history and diffs. Use a connected repository tool or approved CLI for remote facts when needed. Follow the [Git collaboration workflow](collaboration.md#git-collaboration) for mutations and publication. |
| Browser and interface | Use a host browser, Playwright or the project's existing browser runner. When unavailable, use appropriate service or component tests and record interactive and visual checks as unverified. |
| Documentation and research | Use authorized connected sources for project-specific facts and official documentation for current external behavior. Verify the installed version against the relevant documentation and identify unresolved differences. |
| MCP and connected services | Discover tools and their input schemas through the host catalog. Scope calls to the intended server, project and operation. Prefer a read-only call for inspection where available. Recheck availability and schema after a server or tool change. Connect a new service only when the task calls for it and the required authorization exists. [MCP tools specification](https://modelcontextprotocol.io/specification/2025-11-25/server/tools) |
| Code analysis | Use an existing project index, language server or parser such as Tree-sitter where available. Fall back to path and symbol searches using tools such as ripgrep, then inspect the actual definitions and callers. |
| Compatibility inspection | Use authorized source, public interfaces and established diagnostic tools. Use host-supported reverse engineering only for permitted compatibility or maintenance work within the approved scope. |
| Test and deployment | Start with the project's framework and provider tools. Verify the tool's target and effective access. Use [local verification](testing-strategy.md) and [deployment preparation](deployment-strategy.md#prepare-a-release) when live target access is unavailable. |

Apply the [security policy](security-policy.md) to tool inputs and returned content. Keep secrets out of discovery output and handoffs. If a suitable tool is unavailable, choose a permitted equivalent and record which criteria it covers. Report any remaining blocked checks with the missing capability or permission.

## Map the code that matters

1. Inventory tracked or relevant source files, package boundaries, language versions and runtime entry points. Exclude generated outputs, vendored dependencies and sensitive paths unless their contents are specifically needed and authorized.
2. Search for the behavior by symbol, route, configuration key or user-facing string. Use index or semantic results as leads and confirm findings in the current files. Locate definitions, callers, tests, schemas and migrations. Check the installed implementation or declared contract where the behavior crosses a dependency boundary.
3. Follow each affected data or call path through the relevant components. Note existing patterns and similar implementations before adding duplicate logic. For an interface change, record the producer, consumers, compatible versions and evidence that the revised contract works.
4. Give specialists a compact handoff of file paths, symbols, revision, relevant contracts and open questions. Cite sources and observed results. Refresh the map when changes invalidate it.
