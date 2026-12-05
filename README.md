# SOC Analyst Lab Portfolio

Educational cybersecurity labs using synthetic evidence. No production incidents or unperformed tool results are claimed.

## Labs

- [Brute Force Analysis](1-bruteforce-analysis/)
- [Phishing Analysis](2-phishing-analysis/)
- [SOC Alert Dashboard](3-soc-alert-dashboard/)
- [Windows Event Log Investigation](4-windows-event-investigation/)
- [Splunk SIEM Detection](5-splunk-detection/)
- [Wireshark Network Traffic Analysis](6-network-traffic-analysis/)
- [Security Onion Investigation](7-security-onion/)
- [Python IOC Scanner](8-ioc-scanner/)
- [Incident Response Case Study](9-incident-response/)
- [Malware Analysis Foundations](10-malware-analysis/)
- [Vulnerability Assessment](11-vulnerability-assessment/)
- [Active Directory Security Monitoring](12-active-directory-monitoring/)
- [GRC Risk Assessment](13-grc-risk-assessment/)

## Workflow
Review evidence, validate hypotheses, classify severity, document response and record actual results. New labs are starter exercises awaiting hands-on validation. Detection examples require environment-specific configuration. GRC exercises are illustrative, not certification audits.

## Portfolio resources

- [Interactive SOC dashboard](dashboard/) — open index.html locally.
- [Detection engineering](detections/)
- [Python tools](tools/) — generate logs with `python tools/generate_logs.py output.csv --count 600`.
- [ATT&CK coverage](docs/mitre-coverage.md)
- [Incident response playbooks](docs/playbooks.md)
- [Synthetic case report](docs/case-report.md)
- [Interview practice](docs/interview.md)
- [Validation ledger](docs/validation.md)

Run `python -m unittest discover -s tests -v` and `python -m unittest discover -s 8-ioc-scanner -v` from the repository root. Browser and SIEM validation remain manual.
