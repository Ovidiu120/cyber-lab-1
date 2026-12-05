# Splunk SIEM Detection

## Objective
Detect repeated authentication failures in synthetic CSV data.

## Evidence
`sample.csv` contains fictional training records, not collected telemetry. Documentation IP ranges are used where applicable.

## Procedure
Import CSV as lab_auth; configure timestamp extraction; compare counts by source.

## Detection
See detection.txt. Adapt field names and syntax to your environment. Conceptual rules are not deployable configurations.

## ATT&CK mapping
T1110.001

## Validation
Review the sample, execute the relevant lab in an authorized environment, capture actual output and compare with the expected result. Status: not executed; no screenshots or tool results claimed.
