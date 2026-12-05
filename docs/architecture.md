 # Lab architecture

```mermaid
flowchart LR
 A[Synthetic CSV fixtures] --> B[Python detector]
 A --> C[SIEM import - manual]
 B --> D[Analyst triage]
 C --> D
 D --> E[Incident report]
```

No live infrastructure is deployed by this repository.
