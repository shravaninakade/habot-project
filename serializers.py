# Demonstrating the Fail-Closed Gate

This folder exists purely so you can **prove** the pipeline blocks bad code,
per requirement #5 ("Demonstrate how your automated build gate successfully
triggers a Fail-Closed status on invalid or insecure commits").

## How to demonstrate it

1. Push this repo to GitHub (or your own fork).
2. Create a throwaway branch, e.g. `demo/fail-closed`.
3. Temporarily copy `bad_example.py` into the repo root and commit it.
4. Open a PR into `staging`. Watch the "Poka-Yoke Build Gate" Actions run —
   it should fail on **both** the Black/Flake8 job (bad formatting) and the
   Gitleaks job (hardcoded key), then the "Quarantine Notice" job will fire.
5. Screenshot or screen-record the red ❌ status and the quarantine log line.
6. Delete `bad_example.py`, push a clean commit, and show the same PR turn
   green — this proves the gate isn't just decorative, it actually gates.

`bad_example.py` intentionally violates two rules at once:
- No Black formatting (inconsistent spacing/quotes)
- A hardcoded string that matches the `generic-api-key` Gitleaks rule

Do not merge this file into `main` or `staging` — it's a demo artifact only.
