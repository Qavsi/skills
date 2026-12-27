"""Check repository structure and optionally run example probes with Qt 6."""
import os
from pathlib import Path
import re
import sys
import yaml

ROOT = Path(__file__).resolve().parents[1]
PROBES = {
    "qml-review": "clicked(); count = 7; return text === '7'",
    "qml-baseline-ui": "return children[1].x > 0 && children[1].x + children[1].width <= width",
    "qml-accessibility": "return Accessible.name === qsTr('Delete card')",
    "qml-motion-performance": "visible = false; return spin.paused",
}

def fixtures():
    directories = sorted((ROOT / "skills").glob("*/SKILL.md"))
    assert {p.parent.name for p in directories} == set(PROBES)
    for path in directories:
        root = path.parent
        name = root.name
        header, data, body = path.read_text().split("---", 2)
        meta = yaml.safe_load(data)
        assert not header and meta["name"] == name and "explicit request" in meta["description"]
        assert len(body.split()) < 400 and "TODO" not in body
        for link in re.findall(r'\]\(([^)]+)\)', body):
            assert (root / link).is_file(), link
        agent = yaml.safe_load((root / "agents/openai.yaml").read_text())
        assert agent["policy"]["allow_implicit_invocation"] is False
        assert "$" + name in agent["interface"]["default_prompt"]
        for state in ("Before", "After"):
            code = (root / "examples" / (state + ".qml")).read_text().rstrip()
            assert code.endswith("}")
            yield name, state, code[:-1] + "\n    function probe() { " + PROBES[name] + " }\n}"

def run():
    cases = list(fixtures())
    print(f"{len(PROBES)} skills, {len(cases)} examples")
    if "--qt" not in sys.argv:
        return
    os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
    os.environ.setdefault("QT_QUICK_CONTROLS_STYLE", "Basic")
    from PySide6.QtCore import QUrl
    from PySide6.QtGui import QGuiApplication
    from PySide6.QtQml import QQmlApplicationEngine
    app = QGuiApplication([])
    engine = QQmlApplicationEngine()
    for i, (name, state, code) in enumerate(cases):
        engine.loadData(code.encode(), QUrl(f"file:///case{i}.qml"))
        assert len(engine.rootObjects()) == i + 1, (name, state)
        app.processEvents()
        obj = engine.rootObjects()[-1]
        assert obj.probe() == (state == "After"), (name, state)
        print("PASS", name, state)

if __name__ == "__main__":
    run()
