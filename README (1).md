name: Poka-Yoke Build Gate

# Fail-Closed policy: this pipeline is intentionally strict.
# Any linter violation OR any detected secret halts the build
# immediately. There is no "warn and continue" path — the
# build gate either passes cleanly or the merge is blocked.

on:
  pull_request:
    branches: [main, staging]
  push:
    branches: [main, staging]

jobs:
  lint-and-format-check:
    name: "Gate 1 — Lint & Format"
    runs-on: ubuntu-latest
    steps:
      - name: Checkout code
        uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.11"

      - name: Install lint tools
        run: pip install flake8 black

      - name: Run Black (format check only, no auto-fix)
        run: black --check --diff .

      - name: Run Flake8 (style + error linting)
        run: flake8 . --max-line-length=100 --show-source
        # Non-zero exit code here fails the job immediately —
        # GitHub Actions default behavior, no continue-on-error set.

  secret-scan:
    name: "Gate 2 — Hardcoded Secret Detection"
    runs-on: ubuntu-latest
    steps:
      - name: Checkout code
        uses: actions/checkout@v4
        with:
          fetch-depth: 0 # full history so secrets in past commits are also caught

      - name: Run Gitleaks secret scanner
        uses: gitleaks/gitleaks-action@v2
        env:
          GITLEAKS_ENABLE_COMMENTS: false
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
        # gitleaks-action exits non-zero on any finding by default —
        # this is what gives us "Fail-Closed", not "Fail-Open".

  quarantine-on-failure:
    name: "Quarantine Notice"
    runs-on: ubuntu-latest
    needs: [lint-and-format-check, secret-scan]
    if: failure()
    steps:
      - name: Mark build as quarantined
        run: |
          echo "::error::BUILD QUARANTINED — one or more Poka-Yoke gates failed."
          echo "::error::This commit is blocked from merging until lint and secret-scan gates pass cleanly."
          exit 1

  deploy-gate-passed:
    name: "Gate Passed — Eligible for Deploy"
    runs-on: ubuntu-latest
    needs: [lint-and-format-check, secret-scan]
    if: success()
    steps:
      - name: Confirm clean build
        run: echo "All Poka-Yoke gates passed. Build is eligible for the deploy stage."
