---
name: qml-baseline-ui
description: "Inspect or polish Qt Quick layouts, typography, spacing and theme consistency. Use only on explicit request. Skip routine feature work and unrelated reviews."
---

# qml-baseline-ui

Keep the requested scope. For an audit, report only. Edit only when the user requests implementation or fixes. Never run another review automatically.

Read relevant project guidance, determine the supported Qt range and trace the actual consumer. Respect local component APIs. Keep conclusions conditional when build configuration, runtime data or platform settings are missing.

1. Identify one screen and its main action. Read DESIGN.md if present and follow imports through the active style, palette, C++ singletons and shared controls. Confirm each proposed token exists in this build.
2. Trace geometry from the window into the affected item. Check who assigns each dimension, content insets, implicit size, minimum size, text wrapping and space reserved for actions. For a layout child use Layout hints. Avoid competing anchors on the managed axes.
3. Compare a matching sibling in the same state and theme. Preserve intentional exceptions, host styles and existing density. Flag literal values only with evidence of a broken rule or outcome.
4. Verify minimum supported width, long translations, normal and larger fonts, and available theme variants. Check that the main action remains visible and clickable. Request rendered evidence before asserting subjective visual hierarchy.

For an edge case, consult [the field guide](references/guide.md). Compare [Before](examples/Before.qml) and [After](examples/After.qml) only if the pattern matches.

Report the highest-impact findings first. Include file and line, trigger, observed or predicted consequence, smallest correction and verification. Separate checked results from pending checks. If none are supported, say so. When editing, run relevant project checks and summarize the diff.
