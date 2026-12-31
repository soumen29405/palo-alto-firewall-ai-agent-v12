"""Offline dashboard for normalized firewall drift findings."""
import argparse,json,html
from collections import Counter
from pathlib import Path
KINDS=("added","removed","changed","unknown")
def summarize(data):
    if not isinstance(data,dict) or not isinstance(data.get("findings"),list): raise ValueError("expected findings array")
    counts=Counter()
    for f in data["findings"]:
        if not isinstance(f,dict) or not isinstance(f.get("rule"),str) or f.get("type") not in KINDS: raise ValueError("invalid finding")
        counts[f["type"]]+=1
    total=sum(counts.values())
    return {"total":total,"by_type":{k:counts[k] for k in KINDS},"status":"review_required" if total else "no_findings"}
def render(data):
    s=summarize(data)
    cards="".join(f"<li>{k.title()}: {v}</li>" for k,v in s["by_type"].items())
    rows="".join("<tr><td>"+html.escape(f["rule"])+"</td><td>"+html.escape(f["type"])+"</td><td>"+html.escape(str(f.get("field","—")))+"</td></tr>" for f in data["findings"])
    return """<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Firewall Drift Dashboard</title><style>body{font:16px system-ui;max-width:900px;margin:2rem auto;padding:1rem;color:#18324a}section{background:#eef4f8;padding:1rem;border-radius:8px}table{border-collapse:collapse;width:100%}td,th{padding:.7rem;border-bottom:1px solid #ccd;text-align:left}</style><h1>Firewall Drift Dashboard</h1><p>Offline snapshot assessment • Advisory findings</p><section><h2>Summary</h2><p>Total findings: """+str(s["total"])+"</p><p>Status: "+s["status"]+"</p><ul>"+cards+"</ul></section><h2>Findings</h2><table><thead><tr><th>Rule</th><th>Type</th><th>Field</th></tr></thead><tbody>"+rows+"</tbody></table><p>Review findings manually. No live monitoring or remediation.</p></html>"
def main():
    a=argparse.ArgumentParser(description=__doc__); a.add_argument("input"); a.add_argument("--output",default="dashboard.html"); a.add_argument("--summary",default="summary.json"); args=a.parse_args()
    with open(args.input) as f: data=json.load(f)
    report=render(data); summary=summarize(data)
    if Path(args.output).resolve()==Path(args.summary).resolve(): a.error("output paths must differ")
    Path(args.output).write_text(report,encoding="utf-8"); Path(args.summary).write_text(json.dumps(summary,indent=2)+"\n",encoding="utf-8")
if __name__=="__main__": main()
