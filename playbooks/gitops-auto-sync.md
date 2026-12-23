# Playbook: GitOps Auto-Sync

**Freshness:** evidence reviewed 2026-12-23 · versions stated: none stated · docs checked: 2026-12-23 (git pull behaviour, cron environment and overlap locking, GitHub deploy keys, from documentation and guide excerpts; the script was read but not run, and no cron firing was observed)

## WHY

Manual deployment steps get forgotten or delayed. GitOps eliminates this by making the server check for updates on its own.

## WHAT This Delivers

A cron-scheduled script that detects new commits on GitHub and pulls them automatically, zero manual intervention.

## Prerequisites

A Linux host with `git` and `cron`. A clone of the repository at a fixed path, which the script reads from `REPO_DIR`. Non-interactive read access to the remote (the script runs `git fetch` with no login prompt, so the clone needs a deploy key or a public repository). A place the cron user can write the log file; the script writes it inside the repository folder. Branch protection on `main`, because anything merged there reaches the host within one cron interval.

## Steps

1. Write a sync script comparing local HEAD against origin main.
2. If different, pull changes and log the result.

3. Schedule via cron every 5 minutes, using the full path to the script and redirecting its output. Cron runs with a minimal environment (typically `PATH=/usr/bin:/bin`, and no shell profile is read), so a script that works in your shell can fail silently in cron. To stop a slow run overlapping the next one, wrap it in `flock -n <lockfile>`.
4. Add the log file to .gitignore immediately.

## Guardrail Check

This only pulls code, never pushes or deletes automatically. Confirm branch protection prevents unreviewed code reaching main, since anything merged there auto-deploys.

## Reference Implementation

See devops-journey repo, gitops-sync.sh, Session 15. Read directly in the repository: `gitops-sync.sh` (fetch, compare `HEAD` with `origin/main`, pull only when they differ, log each run with a timestamp) and its commit `0f8fee6` (Session 15). Two facts from the documentation bear on it. `git pull` with fast-forward only fails when the local branch has diverged from the remote (current Git documentation lists this as the default; older versions may differ, so pass `--ff-only` explicitly). And a GitHub deploy key is read-only unless "Allow write access" was ticked when it was added, and a write-enabled key can push, so check that the host's key is read-only. The script as written does neither: it calls plain `git pull origin main`, it logs "Sync complete" even when the pull failed, and it has no lock. Prerequisites above are taken from that script, not from a session log: there is no Session 15 log in `session-logs/`, and nothing seen in this review shows the cron job firing. Not covered by the script: a failed pull (local changes or a diverged clone) is logged but not alerted on, and the script only updates files; it does not restart or redeploy anything.
