# Phishing triage playbook
Preserve the original EML and hash it. Review From, Reply-To, Return-Path and trusted gateway Authentication-Results. Inspect URLs without visiting them. Compare display names and domains; verify requests through a separate trusted channel. Record whether anyone clicked or submitted credentials. If confirmed, quarantine messages, revoke affected sessions and reset compromised credentials. Map suspected phishing to T1566 only when evidence supports it.

## Report template
- Case ID / UTC time / analyst:
- Evidence and provenance:
- Indicators / authentication results:
- User interaction and scope:
- Verdict / confidence / severity:
- Containment and follow-up:

Status: procedure drafted; no live email or reputation lookup performed.
