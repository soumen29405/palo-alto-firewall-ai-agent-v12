# Palo Alto Firewall AI Agent V12
## Enterprise Firewall Security Dashboard & Compliance Reporting

Offline static HTML dashboard and machine-readable JSON summary for normalized firewall drift findings. Standalone reporting prototype; it does not collect firewall data or run continuously.

### Run
```bash
python dashboard.py sample_findings.json --output dashboard.html --summary summary.json
python -m unittest discover -s tests -v
```
Open dashboard.html in a browser. Python standard library only.

### Architecture
```text
Normalized findings JSON
         -> schema validation
         -> category aggregation
         -> static HTML dashboard + JSON summary
         -> external human review
```
Input format: `{"findings":[{"rule":"example","type":"changed","field":"source"}]}`. Types: added, removed, changed, unknown. Each row counts as a finding, not a unique rule. The status `no_findings` does not establish compliance or data completeness. No compliance percentage is calculated without an authoritative control inventory and assessment evidence.

No live PAN-OS/Panorama, authentication, web server, LLM, scheduling, historical storage, charts, export to PDF, remediation, or integration with earlier versions. Input files must be trusted local files; output paths should be distinct. Not production-ready.
