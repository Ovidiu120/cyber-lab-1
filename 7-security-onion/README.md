# Security Onion Investigation

## Objective
Correlate synthetic network alerts with connection metadata.

## Evidence
`sample.csv` contains fictional training records, not collected telemetry. Documentation IP ranges are used where applicable.

## Procedure
In a lab, search source and destination in SOC Hunt, pivot to connection logs and inspect available PCAP.

## Detection
See detection.txt. Adapt field names and syntax to your environment. Conceptual rules are not deployable configurations.

## ATT&CK mapping
T1046 (candidate)

## Validation
Review the sample, execute the relevant lab in an authorized environment, capture actual output and compare with the expected result. Status: not executed; no screenshots or tool results claimed.
