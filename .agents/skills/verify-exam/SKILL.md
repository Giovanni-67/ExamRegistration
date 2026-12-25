---
name: verify-exam
description: "Explicit request only. Verify ExamRegistration journeys with the repository's isolated Flask test client checks."
---

# Verify ExamRegistration

Use only on explicit invocation. Read [the journey index](features/README.md) and record the checkout, HEAD and local changes. Use synthetic data only. No live accounts, external writes or publication.

## Doctor
Use the project Python environment and requirements. Verify ownership and readiness of a fresh disposable PostgreSQL 16 service. TEST_DATABASE_URL must specify loopback, explicit port, disposable credentials and /examreg_test with no options. Never print the URL or use .env. If unavailable use the isolated CI job on the exact commit.

## Launch
From the repository root, run `python verify.py` as in .github/workflows/tests.yml. The fixture creates a random schema and loads Flask in process. Require all PostgreSQL cases to execute.

## Drive
Follow each mapped action and check its observable result against the named fixture. Report unavailable cases as blocked. Keep the full CI gate intact.

## Evidence
Keep the command, revision, exit status and individual results in a new run directory outside the checkout. Retain relevant screenshots or redacted test output there before another run. Record retries and skipped tests separately.

## Cleanup
tests/test_postgresql.py drops its own schema. Confirm teardown and dispose only the dedicated test service. Confirm the proof remains readable.
