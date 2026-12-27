---
name: qml-review
description: "Perform a requested QML correctness review of bindings, model roles, delegate reuse, object lifetimes and C++ integration. Use only on explicit request. Skip routine feature work and unrelated reviews."
---

# qml-review

Keep the requested scope. For an audit, report only. Edit only when the user requests implementation or fixes. Never run another review automatically.

Read relevant project guidance, determine the supported Qt range and trace the actual consumer. Respect local component APIs. Keep conclusions conditional when build configuration, runtime data or platform settings are missing.

1. Start with the requested diff or component. Trace a concrete user action into its signal handler, model mutation and dependent binding. Identify the first broken invariant. For a diff distinguish new regressions from pre-existing issues.
2. Inspect writes to bound properties, aliases and state overrides. Confirm whether later changes must propagate. Trace C++ NOTIFY or BINDABLE support and model role notifications before claiming stale UI.
3. For asynchronous work, follow identity across reorder, deletion, Loader deactivation and delegate recycling. Check connection owners and cancellation. Prove the relevant view actually enables pooling before attributing a bug to reuse.
4. Prefer a minimal reproduction or a focused Qt Quick Test. Use the project's qmllint target with generated import paths when available. Treat unresolved imports as an environment issue until confirmed. Exclude style-only findings.

For an edge case, consult [the field guide](references/guide.md). Compare [Before](examples/Before.qml) and [After](examples/After.qml) only if the pattern matches.

Report the highest-impact findings first. Include file and line, trigger, observed or predicted consequence, smallest correction and verification. Separate checked results from pending checks. If none are supported, say so. When editing, run relevant project checks and summarize the diff.
