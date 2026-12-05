# Wireshark Network Traffic Analysis

## Objective
Investigate potential port scanning using synthetic flow records.

## Evidence
`sample.csv` contains fictional training records, not collected telemetry. Documentation IP ranges are used where applicable.

## Procedure
Compare distinct destination ports per source and destination; verify approved scanner inventory.

## Detection
See detection.txt. Adapt field names and syntax to your environment. Conceptual rules are not deployable configurations.

## ATT&CK mapping
T1046 (candidate)

## Validation
Review the sample, execute the relevant lab in an authorized environment, capture actual output and compare with the expected result. Status: not executed; no screenshots or tool results claimed.
