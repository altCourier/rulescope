import subprocess
from pathlib import Path

subprocess.run(
    ["pyreverse", "-o", "mmd", "-p", "ruleengine", "-d", "docs", "src/ruleengine"],
    check=True,
)
diagram = Path("docs/classes_ruleengine.mmd")
text = diagram.read_text(encoding="utf-8")
Path("docs/uml.md").write_text(f"```mermaid\n{text}\n```\n", encoding="utf-8")
diagram.unlink()
Path("docs/packages_ruleengine.mmd").unlink(missing_ok=True)
