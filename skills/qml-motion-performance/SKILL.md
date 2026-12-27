---
name: qml-motion-performance
description: "Diagnose requested Qt Quick scrolling, transition or animation stalls with measured evidence. Use only on explicit request. Skip routine feature work and unrelated reviews."
---

# qml-motion-performance

Keep the requested scope. For an audit, report only. Edit only when the user requests implementation or fixes. Never run another review automatically.

Read relevant project guidance, determine the supported Qt range and trace the actual consumer. Respect local component APIs. Keep conclusions conditional when build configuration, runtime data or platform settings are missing.

1. Define one repeatable interaction and success metric. Record device, Qt version, graphics backend, build type, refresh rate, dataset and warm-up. Keep cold startup separate from repeated gestures.
2. Inspect an available QML Profiler trace around a slow frame. Correlate GUI work, delegate creation, layout, bindings, synchronization, texture uploads and rendering. Distinguish waiting for presentation from CPU work. Without a trace, label causes as hypotheses and give a capture plan.
3. Change one variable per trial. Check active timers and animations in hidden or pooled items, repeated geometry changes and expensive effects. Preserve hit testing, final state, interruption and reduced-motion behavior.
4. Repeat the same interaction on the same target. Report comparable frame intervals, sample count and missed deadlines where measurable. Never infer GPU gains from source edits or a simulator alone.

For an edge case, consult [the field guide](references/guide.md). Compare [Before](examples/Before.qml) and [After](examples/After.qml) only if the pattern matches.

Report the highest-impact findings first. Include file and line, trigger, observed or predicted consequence, smallest correction and verification. Separate checked results from pending checks. If none are supported, say so. When editing, run relevant project checks and summarize the diff.
