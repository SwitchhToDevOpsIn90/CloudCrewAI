# Playbook: Ending an AWS Free Plan Account Without Losing Anything

**Freshness:** evidence reviewed 2026-12-23 · versions stated: none stated · docs checked: 2026-12-23 (plan lifecycle only, from AWS Free Tier FAQ, terms and Billing documentation excerpts; the Route 53, support-plan and Marketplace questions in the last section were not checked)

## WHY

An AWS account opened on the current Free plan does not roll over into pay-as-you-go prices when the plan ends. AWS ends the plan six months after the account was opened, or when the credits run out, whichever comes first, and then closes the account: access to the resources and data is lost, and if nobody upgrades within about 90 days AWS erases the account and its content. The plan cannot be extended. Older guidance describes a twelve-month free allowance and a quiet slide into small bills; for an account opened after 15 July 2025 that picture is wrong, and it is usually discovered in the last week.

The part that catches people: after the plan has expired, downloading your data requires upgrading to a Paid plan first. So whatever must survive has to leave the account before the end date, and the end of the plan is a deadline for the person, not an event the account handles gracefully.

## WHAT This Playbook Delivers

A dated, written decision (upgrade, or let the plan end), an inventory of what the account holds, verified exports of anything that cannot be recreated, pipelines and repositories that no longer depend on the account, and a final sweep proving the state before the end date. The result is that the end date passes without losing data, without a failing pipeline, and without an unplanned bill.

## Prerequisites

Read access to the account, as in environment-discovery.md. A human who is authorised to decide whether the account is kept. Access to the Billing and Cost Management console and to the email address the account uses. The resource ledger template (templates/resource-ledger.md). The decommission playbook (decommission-and-data-deletion.md) for deletion order if resources are removed, and the cost playbook (free-tier-verification.md) for reading the credit balance.

## Steps

1. Find both dates. On the Billing and Cost Management home page, read the remaining credit balance and the free plan end date. The plan ends at the earlier of six months after the account was opened and the credits running out, so spending faster than planned moves the date forward. Write down the end date and the date about 90 days later when AWS erases an account that was not upgraded. Set reminders at four weeks, two weeks and one week before the end date, outside the account.

2. Decide, with the person who owns the account, and write the decision down with the date. The options are to upgrade to a Paid plan, which keeps the account and leaves unused credits usable for their remaining life (AWS says up to 12 months from sign-up), or to let the plan end, which closes the account. Letting the date pass is itself the second decision, so never leave it unmade. If the account will be upgraded, do it directly in the Billing console: AWS's FAQ says an upgrade done by joining an AWS Organization or setting up a Control Tower landing zone makes the Free Tier credits expire immediately.

3. Inventory read-only what the account holds, using the sweeps already proven for teardown (clusters, CloudFormation stacks, NAT gateways in available or pending state, VPCs tagged for the cluster) and the things that cost nothing but matter: S3 buckets, container registries and their images, IAM roles, users, OIDC providers and Roles Anywhere trust anchors, budgets, saved Cost Explorer reports, log groups, hosted zones and anything else the discovery playbook finds. Mark each item as recreatable from source, not recreatable, or sensitive.

4. Export what cannot be recreated, before the end date, and check each export by opening or restoring a sample. A copy that was never opened is not a backup. Typical candidates: object storage contents, database dumps, billing records for the books, and policy and trust documents (keep those in the repository as templates with a placeholder for the account ID). Images that can be rebuilt from source and re-pushed elsewhere do not need exporting; images that cannot be rebuilt do. Terraform state files hold secrets in plain text, so export state to encrypted storage outside any repository, never into one.

5. Remove every dependency on the account from outside it. Switch the deploy job off with the repository-level condition from the OIDC deploy playbook (the deploy job skipped, every other job still green), remove or empty the CI secrets that name role ARNs and registry addresses, retire Jenkins credentials and the Roles Anywhere certificate, and update any README, demo link or monitoring that promises a live service. In public repositories use placeholders, never the account ID.

6. Rehearse the world without the account. Run the normal pipeline on the main branch with the deploy switched off and confirm every job is green and the deploy job is skipped, with no approval request waiting. This is the same proof the OIDC deploy playbook uses after a teardown, applied to the whole project.

7. A few days before the end date, run the sweeps again and read the cost view for new usage since the last check. The sweeps must come back empty for anything that bills, the list of exports must be complete, and the account's email address must be reachable, because AWS's terms refer to a notification that the plan has expired and the 90-day window runs from it.

8. After the end date, expect access to fail, and do not treat a denied call as proof of what was deleted or kept. If something was forgotten, the recovery path is to upgrade within the window, retrieve it, and then decide again; AWS recommends closing the account once the data is retrieved to prevent any further billing. After the window the account and its content are erased.

9. Record the result in the ledger and the project's notes: what was kept and where, what was deliberately lost, the dates, and who decided. Add what actually happened to this playbook.

## Guardrail Check

Never let the end date arrive without a written decision. Never assume a twelve-month free allowance for an account opened after 15 July 2025; read which model the console shows. Never rely on the account for the only copy of anything. Never call an export good until a sample was opened or restored. Never put state files, keys or other secrets into a public repository to save them. Never join an AWS Organization to upgrade if the credits still matter. Never put the account ID in a public repository or log. Never read a denied call after the end date as evidence about what was deleted.

## Reference Implementation

Not yet proven in this project. The plan lifecycle facts (six-month limit or credits, automatic closure, no extension, the roughly 90-day window, upgrade needed to download data, the Organizations trap) come from AWS documentation excerpts read on 23 December 2026, not from running the sequence; the AWS pages disagree about how long Free Tier credits last after an upgrade (six months in the FAQ, twelve in the terms), which is why step 2 says to read the date in the console. The inventory sweeps and the deploy-off, all-green state are proven in the EKS teardown and OIDC deploy playbooks (see those playbooks' reference sections); the whole sequence has not been run end to end. The first real run will be on this project's own learning account, and this playbook will be updated with what that run shows.

Not checked in this review: whether domain registrations or Route 53 hosted zones survive or block account closure, how a support plan or a Marketplace subscription behaves at closure, and whether the closure notice is sent only by email.
