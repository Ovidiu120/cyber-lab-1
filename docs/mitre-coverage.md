# ATT&CK coverage matrix

| Technique | Evidence | Status |
|---|---|---|
| T1110.001 Password Guessing | Synthetic auth burst | Python correlation tested previously; SIEM pending |
| T1566 Phishing | Email indicators | Manual validation pending |
| T1046 Network Service Discovery | Flow diversity | Hypothesis, not proof |
| T1078 Valid Accounts | Account timeline | Hypothesis |
| T1098 Account Manipulation | Event 4728 | Experimental |
| T1136.002 Domain Account | Event 4720 | Experimental; event alone does not establish domain scope |

Coverage means candidate detection logic, not demonstrated adversary emulation.
