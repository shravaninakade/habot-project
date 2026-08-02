# HabotConnect Hiring Project — Shravani
Contact: 8421770128

## Scenario Response

A junior developer's push exposed two failures at once: hardcoded credentials
reaching the repo, and an unvalidated schema breaking downstream analytics.
This submission treats those as **one systemic problem**, not two separate
bugs: neither should have been *possible* given the right guardrails. The
three tasks below form a single pipeline, not three unrelated exercises.

## Architecture Overview

```
Incoming JSON payload (student onboarding form)
        |
        v
[Task 3] StudentOnboardingSerializer — DCYN field-by-field validation
        |
        |-- FAIL --> stays quarantined, never leaves the app layer
        |
        v (PASS)
[Task 1] D0 Raw Landing (GCS bucket, write-only via pipeline SA)
        |
        v
[Task 1] D1 Staged/Enforced (BigQuery, row-level security on consent_given)
        |
   (all of the above only ever deploys through...)
        v
[Task 2] Poka-Yoke CI/CD gate — lint + secret scan, fail-closed
```

The reasoning: Task 2 is what prevents the *code path* that writes to D0/D1
from ever containing a hardcoded secret. Task 3 is what prevents *bad data*
from ever reaching D1. Task 1 is the infrastructure that enforces both
zones stay separated by IAM, not by convention.

## Folder Layout

```
habot-project/
├── terraform/
│   ├── main.tf                          # Task 1
│   └── schemas/student_onboarding_schema.json
├── .github/workflows/poka-yoke-gate.yml # Task 2
├── .gitleaks.toml                       # Task 2 secret rules
├── demo-fail-case/                      # proof the gate actually blocks bad commits
├── django/
│   ├── models.py                        # Task 3
│   ├── serializers.py                   # Task 3
│   ├── dcyn_validators.py               # Task 3
│   └── test_serializers.py
└── docs/
    └── row_access_policy.sql            # RLS DDL referenced by Task 1
```

## Known Trade-offs (worth stating honestly in the interview)

- Terraform's BigQuery provider doesn't natively support row access
  policies yet, so RLS is applied via a `local-exec` provisioner calling
  `bq query`. In a real production setup I'd move this to a dedicated
  migration step in the CI/CD pipeline rather than embedding it in `terraform apply`.
- The region default is `europe-west2` — swap for whatever region actually
  hosts HabotConnect's other GCP resources.
- This is a staging-scenario prototype, not a hardened production config —
  e.g. it doesn't cover VPC Service Controls or CMEK, which I'd raise as
  next steps if this were a real deployment.
