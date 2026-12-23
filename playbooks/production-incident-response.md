# Playbook: Production Incident Response

**Freshness:** evidence reviewed 2026-12-23 · versions stated: none stated · docs checked: 2026-12-23 (process playbook, read for tool and version claims; none found that documentation could confirm or contradict, and its conventions are this framework's own)

## WHY

A production system going down or degrading is genuinely different from the specific incident types this framework already covers — it is not necessarily a leaked secret (secrets incident response) and not necessarily a deployment needing rollback (release management), though it may turn out to be either. The critical first need during a real incident is fast, calm, structured diagnosis — determining what is actually happening before deciding what to do about it, since acting on an incorrect assumption during an incident often makes things worse, not better.

## WHAT This Playbook Delivers

A calm, structured process for triaging a production issue from first detection through resolution, correctly distinguishing genuine severity from a minor, low-impact issue, and routing to the appropriate specific playbook (release management for a bad deploy, secrets incident response for a credential exposure) once the actual cause is understood — rather than guessing at a fix before genuinely understanding the problem.

## Prerequisites

Monitoring and alerting already in place, per the server monitoring playbook, so an incident is detected rather than only discovered through user reports. Access to relevant logs and metrics for the affected system. If no monitoring exists (the problem was reported by users), say so, then build a minimal view first: reproduce the failing request yourself, read the application and load balancer logs, and check the platform's own health metrics.

## Steps

1. Confirm the incident is genuinely real before treating it as one — check whether an alert reflects an actual user-facing problem or a monitoring false positive, using the same verification discipline as the free tier verification playbook: check an independent source before accepting a single signal as ground truth.

2. Assess actual impact honestly and specifically: how many users or what portion of functionality is affected, not a vague sense that "something is wrong" — this determines genuine urgency and whether this is a full incident or a minor issue that can wait for normal-priority investigation.

3. Communicate status honestly and promptly to the human operator the moment genuine impact is confirmed, before root cause is fully understood — an accurate "we know something is wrong and are investigating" is more valuable at this stage than delaying communication until a complete explanation exists.

4. Check recent changes first, specifically anything deployed or configured in the recent window before the incident began — a recent deployment is one of the most common actual root causes, and checking this first is faster than starting from a broad, unfocused investigation.

5. Diagnose using actual evidence from logs and metrics rather than assumption — reproduce or directly observe the actual failure where possible, rather than theorizing about probable causes without checking.

6. Once the actual cause is identified, route to the specific playbook matching that cause: a bad deployment needs the release management playbook's rollback procedure; an exposed credential needs the secrets incident response playbook; a resource exhaustion issue may need the cloud cost optimization playbook's rightsizing guidance applied urgently rather than as scheduled review.

7. After resolution, write a brief, honest record of what happened, the actual root cause, and what will change to prevent recurrence — including adding a new automated test (per the testing and QA playbook) if the specific failure mode was not already covered by an existing test.

8. Severity guide, to decide urgency and update cadence: SEV1 is a full outage or data loss risk affecting most users (update at least every 30 minutes); SEV2 is a major feature down or roughly a quarter or more of users affected (every hour); if the share is unknown, treat it as the higher severity until measured; SEV3 is a minor or contained issue (normal priority). Apply it at step 2.

9. Common causes of sudden 500 errors to check, in roughly this order: a recent deployment or config change; an expired certificate or credential; the database (connections exhausted, disk full, failover); a failing upstream dependency; resource exhaustion (memory, CPU, disk); DNS or network changes; for Kubernetes, pods crash-looping or failing readiness (see kubernetes-core-and-networking.md). Treat the list as prompts for evidence-gathering, not as conclusions.

10. Customer communication follows customer-communication-and-postmortems.md, and production changes follow the Production section of the guardrails file. A rollback to the last known-good release is the usual fast containment, but only if the rollback has been practised (release-management.md) and the operator has pre-authorised it.

Steps 8 to 10 are standard practice, not yet exercised in a real session.

## Guardrail Check

Never apply a fix without first confirming the actual root cause through real evidence — acting on a plausible-sounding but unverified theory during an active incident risks masking the real problem or introducing a second issue. Never delay honest status communication to the human operator while waiting for a complete explanation — communicate what is genuinely known as soon as it is known.

## Reference Implementation

This is a foundational team-operating practice rather than a single traced incident, structured to route into this framework's existing, more specific incident playbooks (secrets incident response, release management) once actual root cause is established, rather than duplicating their specific remediation steps here.

Evidence check: this playbook has not been used on a real client engagement; `docs/coverage.md` lists it as practice. The only test of it is routing scenario S3 in `evals/scenarios.md`, which checks that an agent picks the playbook and keeps its guardrails; it appears in the 2026-11-07 baseline results in `evals/results/`, and its outcome was not reread for this review. Not tested: the steps themselves on live work, and whether a person following them gets a better result than without them. The severity thresholds and update cadences are this framework's own convention, not a published standard.
