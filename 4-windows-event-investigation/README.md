# Windows Event Log Investigation

## Objective
Analyze failed and successful Windows logons; Event IDs 4625 and 4624.

## Evidence
`sample.csv` contains fictional training records, not collected telemetry. Documentation IP ranges are used where applicable.

## Procedure
Review source address, logon type, account and time; distinguish service accounts and mistyped passwords.

## Detection
See detection.txt. Adapt field names and syntax to your environment. Conceptual rules are not deployable configurations.

## ATT&CK mapping
T1110.001 (suspected password guessing)

## Validation
Review the sample, execute the relevant lab in an authorized environment, capture actual output and compare with the expected result. Status: not executed; no screenshots or tool results claimed.
