# Security policy

CloudCrewAI is a library of playbooks, guardrails and small tools (shell and Python) that an AI agent follows while working on cloud infrastructure. A mistake here can lead someone to expose a secret, widen permissions or delete data, so reports are welcome and taken seriously.

## Supported versions

Only the `main` branch is supported. There are no tagged releases yet; fixes land on `main` through a pull request that passes the required checks.

## What to report

- A playbook step, guardrail or hook that would let an agent skip a human approval, widen permissions, expose a secret or delete data without saying so.
- A bug in anything under `tools/` or `hooks/` that makes a check pass when it should fail (for example a secret that `tools/scan-secrets.sh` misses, or a destructive command the policy hook lets through).
- A secret, token, account identifier or private detail committed anywhere in the repository or its history.
- A workflow file under `.github/workflows/` that could be abused (an unpinned action, a token with more permission than the job needs).

Wrong or outdated advice that carries no safety impact (a stale version number, a broken link) is not a vulnerability: open an ordinary issue.

## How to report

Use GitHub's private vulnerability reporting: open the repository's **Security** tab and choose **Report a vulnerability**. Please do not open a public issue or pull request for a security problem, and do not paste the secret itself into a report; say where it is and what kind it is.

If the **Report a vulnerability** option is not shown, open a public issue that says only "I have a security report and need a private channel", with no details, and a maintainer will reply with another route.

A useful report names the file and line, says what an agent or a reader could be led to do, and gives the smallest steps that show it.

## What to expect

This is a small project maintained by one person, so there is no promised response time and no bounty. Reports are read and answered on a best-effort basis, a confirmed problem is fixed on `main` with credit to the reporter if they want it, and anything that exposed a real credential is treated as a leak: the credential is revoked first, then the repository is fixed.

## What this policy does not cover

The behaviour of any AI model that follows these playbooks, and anything that runs in your own cloud account, is your responsibility to review before use. The playbooks say which steps need a named human approval; they do not replace that approval.
