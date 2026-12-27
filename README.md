# Qavsi Skills

Four independent, opt-in skills for native Qt 6 / Qt Quick projects. Each includes a short workflow, a field guide and two small QML components. No Qavsi theme or web runtime is required.

| Skill | Try this prompt |
| --- | --- |
| [qml-baseline-ui](skills/qml-baseline-ui/SKILL.md) | Use $qml-baseline-ui to check whether the Kanban toolbar survives long translations at minimum width. |
| [qml-review](skills/qml-review/SKILL.md) | Use $qml-review on this diff. Trace the selected card through reorder and an asynchronous save. |
| [qml-motion-performance](skills/qml-motion-performance/SKILL.md) | Use $qml-motion-performance to diagnose a stall during drag auto-scroll. Separate measured facts from hypotheses. |
| [qml-accessibility](skills/qml-accessibility/SKILL.md) | Use $qml-accessibility to trace keyboard focus when a dialog deletes its opening row. |

## Install with Skillshare

From a local checkout, save its absolute path before switching to the target project. Run the following in the same shell. Replace the project path. Initialize project mode once if needed.

```sh
QAVSI_SKILLS="$(pwd)/skills"
cd /path/to/your/project
skillshare init -p
skillshare install "$QAVSI_SKILLS/qml-review" -p --dry-run
skillshare install "$QAVSI_SKILLS/qml-review" -p
skillshare sync -p
```

Select your desired agent targets during setup. Repeat the install step for individual skills. Inspect the preview for name collisions. Keep the local source available. See [Skillshare install](https://skillshare.runkids.cc/docs/reference/commands/install/) for source options.

Alternatively, copy any complete skill folder into a supported agent skills directory. Use one manager per target. There are no hooks or background jobs.

## Project policy

Codex metadata disables implicit invocation. Other clients may ignore this setting. Add this sentence to the project's agent guidance for consistent behavior:

> Run QML audits only when explicitly requested. Read the relevant DESIGN.md and project guidance first. Report findings without edits unless fixes are requested.

Use the original [create-design-md and improve-ui](https://github.com/ibelick/skills) independently for general design documentation and audits. Keep project tokens, theme choices and Qt version constraints in the consuming project.

## Verify

Use Python 3.10+ in a virtual environment. PyYAML is sufficient for structural checks. The optional Qt probes require PySide6 and a working Qt platform plugin.

```sh
python -m pip install PyYAML
python tests/check.py
python -m pip install PySide6
python tests/check.py --qt
```

The probes run both versions of each example under the Basic style and expect only After to pass. They check button bounds, binding updates, the explicit accessible name and an animation's paused state. They do not measure frame rates or test assistive technologies. Validate real UI behavior on the target device.

Each skill is independently distributable. Keep the MIT notice with redistributed copies.
