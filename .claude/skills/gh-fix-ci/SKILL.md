---
name: gh-fix-ci
description: Debug and fix failing GitHub Actions PR checks using gh, exact run/head revisions, logs and local reproduction. Continue fixes already authorized by the user; route other CI providers to their available tools.
---

# GitHub Actions CI diagnosis and repair

Adapted from OpenAI's `gh-fix-ci`; provenance/license: [UPSTREAM.md](UPSTREAM.md).
A request to fix CI authorizes the necessary local diagnosis, implementation and
verification. Inspection-only requests remain read-only. Follow the repository's
commit, push, PR and rerun authorization.

## Workflow

1. Resolve the repository/host, PR, head SHA and failed workflow/run/job. Check
   host-specific gh authentication. If it fails, inspect local workflow/code/log
   artifacts and any available authorized connector; request access only when needed.
2. Run the bundled read-only inspector, resolving `<skill-dir>` to this skill directory:

   ```bash
   python <skill-dir>/scripts/inspect_pr_checks.py --repo . --pr 123 --json
   ```

   It handles check-field drift, run logs and job-log fallback. Nonzero can mean CI
   failures remain; inspect the output. No failing checks does not prove all required
   checks completed: report pending, cancelled, skipped and missing checks separately.
3. Confirm this PR head and run attempt. Read a bounded failure excerpt, relevant
   workflow/config and implicated code. Recover versions and inputs before attributing
   a regression. For external checks retain the URL and use that provider's available
   tool when within scope.
4. State diagnosis, evidence and repair briefly. Implement an already authorized fix
   without another approval gate. For diagnosis-only tasks provide the concrete finding
   and proposed fix. An optional planning skill is not a prerequisite.
5. Run relevant local tests and inspect the diff. Remote rerun/push follows actual
   authorization; local green does not mean remote green. If rerun is authorized,
   collect the exact run/head result and iterate on observed failures.
6. Report root cause vs hypothesis, changes, actual validation and remaining checks.
   Missing logs or an unrelated successful run do not establish success.

## Manual fallback

```bash
gh pr view 123 --json number,url,headRefOid,statusCheckRollup
gh pr checks 123 --json name,state,bucket,link,workflow
gh run view RUN_ID --json conclusion,status,url,headSha,event
gh run view RUN_ID --log-failed
```

Use fields supported by the installed CLI. For pending logs query the failed job log
through the same repository host. Protect tokens and private log content.
