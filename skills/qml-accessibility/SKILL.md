---
name: qml-accessibility
description: "Audit or fix an explicitly requested Qt Quick keyboard, focus or assistive technology flow. Use only on explicit request. Skip routine feature work and unrelated reviews."
---

# qml-accessibility

Keep the requested scope. For an audit, report only. Edit only when the user requests implementation or fixes. Never run another review automatically.

Read relevant project guidance, determine the supported Qt range and trace the actual consumer. Respect local component APIs. Keep conclusions conditional when build configuration, runtime data or platform settings are missing.

1. Map a single route from the initiating control through completion or cancellation. Check expected platform keyboard conventions, focus policy and existing shortcuts. Identify each actionable item's name, role, state and action.
2. Prefer existing controls with built-in activation. Inspect accessible semantics inherited from the control before adding attached properties. Give icon-only actions localized, outcome-oriented names. Keep visible labels and spoken names consistent.
3. Exercise forward and reverse traversal, keyboard activation, disabled states, modal entry, dismissal and focus return. Confirm focus remains visible while scrolling and after model changes. Check pointer behavior still works.
4. Check the platform accessibility tree or screen reader when available. Report source inspection, keyboard testing and assistive-technology testing separately. Never claim compliance from markup alone.

For an edge case, consult [the field guide](references/guide.md). Compare [Before](examples/Before.qml) and [After](examples/After.qml) only if the pattern matches.

Report the highest-impact findings first. Include file and line, trigger, observed or predicted consequence, smallest correction and verification. Separate checked results from pending checks. If none are supported, say so. When editing, run relevant project checks and summarize the diff.
