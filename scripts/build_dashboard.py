"""Injects the illustrative metrics into the dashboard template -> docs/index.html."""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
data = json.loads((ROOT / "data" / "illustrative_metrics.json").read_text())
tpl = (ROOT / "scripts" / "dashboard_template.html").read_text()
(ROOT / "docs" / "index.html").write_text(tpl.replace("/*DATA*/null", json.dumps(data, separators=(",", ":"))))
print("docs/index.html written")
