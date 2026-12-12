import re
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / "evidence"

scenarios = {
    "Healthy baseline": "healthy-validation.txt",
    "Spine isolation": "degraded-validation.txt",
    "Network recovery": "recovered-validation.txt",
    "Fresh deployment": "reproducibility-results.txt",
}

rows = ""

for name, filename in scenarios.items():
    report = (EVIDENCE / filename).read_text()
    passed = int(re.search(r"Passed: (\d+)", report)[1])
    total = int(re.search(r"Total checks: (\d+)", report)[1])
    percent = passed / total * 100

    rows += f"""
    <div class="scenario">
        <strong>{name}</strong>
        <span>{passed}/{total}</span>
        <div class="track">
            <div class="bar" style="width:{percent}%"></div>
        </div>
    </div>
    """

coverage = json.loads(
    (ROOT / "coverage.json").read_text()
)["totals"]["percent_covered"]

benchmark = (
    EVIDENCE / "failover-benchmark.txt"
).read_text()

withdrawal = float(re.search(
    r"Failed path withdrawn: ([\d.]+)", benchmark
)[1]) * 1000

restoration = float(re.search(
    r"ECMP restored: ([\d.]+)", benchmark
)[1]) * 1000

traffic = (
    EVIDENCE / "continuous-traffic.txt"
).read_text()

loss = float(re.search(
    r"([\d.]+)% packet loss", traffic
)[1])

app = (
    EVIDENCE / "application-failover.txt"
).read_text()

success = int(re.search(
    r"Successful: (\d+)", app
)[1])

total_requests = int(re.search(
    r"Total requests: (\d+)", app
)[1])

metrics = [
    ("Infrastructure Nodes", "8"),
    ("Network Links", "9"),
    ("Validator Coverage", f"{coverage:.0f}%"),
    ("Path Withdrawal", f"{withdrawal:.0f} ms"),
    ("ECMP Restoration", f"{restoration:.0f} ms"),
    ("ICMP Delivery", f"{100-loss:.0f}%"),
    ("HTTP Resilience", f"{success}/{total_requests}"),
    ("BGP Sessions", "6"),
]

cards = "".join(
    f'<div class="card"><small>{label}</small>'
    f'<h2>{value}</h2></div>'
    for label, value in metrics
)

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Data Center Fabric Assurance</title>
<style>
body {{
 background:#0f172a;color:#e2e8f0;
 font-family:Arial,sans-serif;
 max-width:1100px;margin:auto;padding:35px;
}}
h1 {{color:#38bdf8}}
h2 {{color:#4ade80;margin:12px 0}}
.grid {{
 display:grid;
 grid-template-columns:repeat(auto-fit,minmax(200px,1fr));
 gap:16px;
}}
.card,.scenario {{
 background:#1e293b;border:1px solid #334155;
 border-radius:12px;padding:20px;
}}
.scenario {{margin-bottom:12px}}
span {{float:right}}
.track {{
 background:#ef4444;height:12px;
 border-radius:6px;margin-top:15px;overflow:hidden;
}}
.bar {{background:#22c55e;height:100%}}
small,p {{color:#94a3b8}}
footer {{
 border-top:1px solid #334155;
 margin-top:30px;padding-top:20px;
}}
</style>
</head>
<body>
<small>NETWORK ENGINEERING / NETDEVOPS / RELIABILITY</small>
<h1>Data Center Fabric Assurance</h1>
<p>Spine-Leaf Infrastructure | eBGP | ECMP | Python Automation</p>

<div class="grid">{cards}</div>

<h2>Network Regression Lifecycle</h2>
{rows}

<footer>
<strong>Jayanth Velisala</strong>
<p>Independent virtual data center engineering project.</p>
<p>Snapshot dashboard generated from captured laboratory evidence.
Timings are individual lab observations.
HTTP resilience was measured after convergence.
Infrastructure counts describe the configured topology.
Coverage applies to the validator module only.</p>
</footer>
</body>
</html>
"""

output = ROOT / "fabric-dashboard.html"
output.write_text(html)

print(f"[PASS] Dashboard generated: {output}")
