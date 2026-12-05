# Active Directory Security Monitoring

## Objective
Investigate simulated privileged group membership changes.

## Evidence
`sample.csv` contains fictional training records, not collected telemetry. Documentation IP ranges are used where applicable.

## Procedure
Review Windows Event ID 4728, actor, target group and approved change ticket.

## Detection
See detection.txt. Adapt field names and syntax to your environment. Conceptual rules are not deployable configurations.

## ATT&CK mapping
T1098 (candidate)

## Validation
Review the sample, execute the relevant lab in an authorized environment, capture actual output and compare with the expected result. Status: not executed; no screenshots or tool results claimed.
