# Playbook: Secrets Incident Response

**Freshness:** evidence reviewed 2026-12-23 · versions stated: none stated · docs checked: 2026-12-23 (AWS key prefixes, deactivating a key and the last-used lookup, and GitHub token prefixes, from AWS and GitHub documentation excerpts; Slack token formats, gitleaks and truffleHog, Secrets Manager rotation and git filter-repo were not checked)

## WHY

A hardcoded secret being discovered is not a hypothetical risk exercise — it is one of the most common real incidents any cloud engagement will face, and the specific secret type will differ every single time. This playbook exists because the exact fix always varies, but the reasoning process to get there does not.

## WHAT This Playbook Delivers

A repeatable four-step process for responding to ANY discovered secret — regardless of whether it is an AWS key, a database password, a third-party API token, or an SSH key — moving from detection to full resolution without guessing at each new incident from scratch.

## Prerequisites

Read or execute access to the location being audited (a repository, a live server, a container image). Sufficient permissions in whichever service issued the exposed credential to actually revoke or rotate it once found.

## Steps

1. Detect using the right pattern for the secret type actually being searched for. Generic words like "password" and "secret" catch some cases; recognizing actual credential shapes catches more. AWS keys start with AKIA (long-term, for an IAM user or the root user) or ASIA (temporary, issued by STS; a temporary key also comes with a session token and expires). GitHub tokens start with ghp_ (classic personal), github_pat_ (fine-grained personal), gho_ (OAuth), ghu_ (app user), ghs_ (app installation) or ghr_ (app refresh); GitHub began rolling out a longer stateless ghs_ format in April 2026, so a scanner must not assume a fixed token length. Slack tokens start with xox. Database connection strings follow a protocol://user:password@host pattern. Private keys contain a distinctive BEGIN PRIVATE KEY header. For any engagement beyond a small known codebase, use a dedicated scanner such as gitleaks or truffleHog rather than relying on manual grep patterns alone, since these tools check hundreds of known formats and use entropy analysis to catch unrecognized ones.

2. Contain immediately using whichever mechanism the issuing service actually provides. An AWS access key gets deactivated in IAM Console or via aws iam update-access-key with --status Inactive, which stops programmatic use but leaves the key in place and reversible. A GitHub token gets revoked under Developer settings. A database password gets changed directly, which invalidates every existing connection using the old value simultaneously. A third-party API key (Stripe, Twilio, SendGrid, or similar) gets revoked or rolled from that specific service's own dashboard. An SSH key gets removed from the authorized_keys file of anything that trusted it. The specific action varies; the urgency and immediacy do not.

3. Decide between rotating to a new static credential or eliminating the category of static credential entirely, by asking whether a role-based or temporary-credential alternative exists for this specific service. AWS workloads running on EC2, Lambda, or ECS can eliminate static keys entirely using an IAM Role. Database access from an AWS-hosted application can often eliminate static passwords using AWS Secrets Manager or IAM database authentication. Many third-party SaaS APIs have no equivalent system and genuinely require rotating to a new static key — in that case, store the replacement in a secrets manager or a properly gitignored .env file, never hardcoded again, and set a recurring reminder to rotate it periodically regardless.

4. Choose manual console work or CLI automation based on whether this specific task is a one-time incident or something that will recur. A single client's single exposed key, handled once, is reasonably done manually in the console, especially when visual confirmation of the full picture matters or when the CLI itself lacks the needed permission. Anything that will repeat — across multiple servers, multiple clients, or on any kind of schedule — should be scripted and considered as a candidate for its own dedicated playbook here.

5. Assess whether the credential was abused, as a read-only step. For an AWS key: `aws iam get-access-key-last-used` for when and with which service and region it was last used (the reference says the date can be empty in some situations, so an empty answer is not proof the key was never used), and a CloudTrail review for the period since exposure (unfamiliar IP addresses, new IAM users, keys or roles, resources created in unusual regions, access to storage). Check billing for spikes. Label the result confirmed, inferred or unknown; absence of evidence is not proof nobody copied the key.

6. Treat anything exposed in a public repository as already compromised, even if it was only there briefly, because automated scanners harvest keys within minutes. Containment (step 2) comes first. Removing the secret from the current files is necessary but does not un-expose it. Rewriting git history (for example with git filter-repo) is a force-push that changes every commit hash and affects all collaborators, so it needs human approval; it is secondary once the credential is dead. Also consider forks, clones, cached views and any hosting-provider secret-scanning alert or provider notice that needs a reply.

7. Deactivate first, delete later. Deactivating a key is reversible if a live service turns out to depend on it; delete it only after the replacement is confirmed working and nothing depends on the old one.

8. Add prevention: run `tools/scan-secrets.sh` (or a dedicated scanner) before every commit, and consider a pre-commit hook or CI scan.

Steps 5 to 8 are standard incident practice, not yet exercised in a real session.

## Guardrail Check

Never leave real credential values in any saved documentation, chat log, or screenshot, even after the credential has been fully revoked or deleted — always redact to a masked placeholder. Never delay containment to first investigate root cause; contain first, understand afterward. Confirm with the human operator before considering an incident fully closed if the exposed secret had access to production client data, regardless of how quickly it was contained.

## Reference Implementation

See github.com/SwitchhToDevOpsIn90/devops-journey, Session 19 — a real incident where an active AWS access key was found in plaintext on a live server, contained by deactivation, then resolved architecturally by migrating to an IAM Role rather than merely rotating to a new key, with the old credential subsequently fully deleted. Read directly: `session-logs/session19-env-vars-and-secrets.md`, which records the finding on the server, deactivation then deletion of the key, a least-privilege policy, the instance role, the credentials file removed and `aws sts get-caller-identity` showing the assumed role. It also records that attaching the role first broke Session Manager until `AmazonSSMManagedInstanceCore` was added. The log is the session's own summary; no pasted terminal output was read. Not seen: a last-used or CloudTrail check of whether the key had been abused, a key exposed in a public repository (the secret sat on a server, so the public-repository path in step 6 has not been exercised), and any secret-scanner run as part of this incident.
