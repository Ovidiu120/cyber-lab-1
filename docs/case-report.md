# Synthetic case report: authentication burst

Scope: generated training dataset, not a real incident. Scenario injects ten failures for target from 192.0.2.99 at 10:10 UTC. Hypothesis: password guessing. Expected detector output: one five-minute bucket with ten failures. No successful compromise inferred. Review account ownership, MFA, source context and legitimate retries. Proposed response: monitor, investigate, rate-limit if appropriate and escalate corroborated compromise. Actual CI evidence is tracked in validation.md; no live SIEM execution claimed.
