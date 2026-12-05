# Python IOC Scanner

## Objective
Match exact IP indicators against structured logs.

## Evidence
`sample.csv` contains fictional training records, not collected telemetry. Documentation IP ranges are used where applicable.

## Procedure
Run the included Python script against sample.csv and review matches.

## Detection
See detection.txt. Adapt field names and syntax to your environment. Conceptual rules are not deployable configurations.

## ATT&CK mapping
Not applicable: indicator matching alone does not establish a technique.

## Validation
Review the sample, execute the relevant lab in an authorized environment, capture actual output and compare with the expected result. Status: not executed; no screenshots or tool results claimed.
