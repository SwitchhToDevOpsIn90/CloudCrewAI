# Playbook: Free Tier and Cost Verification

**Freshness:** evidence reviewed 2026-12-23 · versions stated: none stated · docs checked: 2026-12-23 (plan lifecycle only, from AWS Free Tier FAQ, terms and Billing documentation excerpts; the CLI commands and console wording in steps 1 to 3 were not re-checked)

## WHY

A client on a free tier or credits-based AWS account can see an alarming Budget or Cost Explorer number and panic, assuming real money is being charged, when the actual bill is zero. Conversely, assuming everything is free without checking is how real surprise charges happen. This playbook exists to get a definitive, real answer either way.

## WHAT This Playbook Delivers

A clear, verified answer to "am I actually being charged real money right now," cross-checked across three independent AWS data sources, plus a concrete number for how much runway (credits and days) remains before that could change.

## Prerequisites

AWS CLI configured with budgets:ViewBudget, ce:GetCostAndUsage, and ec2:DescribeTags permissions (or equivalent read access to Cost Explorer and Budgets for the resources in question).

## Steps

1. Check the AWS Budget status first, if one exists, using aws budgets describe-budget. Note the ActualSpend figure, but do not treat it as final — Budget figures can reflect estimation or credit-accounting rather than confirmed billing.

2. Cross-check against Cost Explorer directly, using aws ce get-cost-and-usage grouped by service. This shows real per-service cost, which is normally the more reliable number for what has actually been billed.

3. If the two numbers disagree, check the actual Billing and Cost Management home page in the AWS Console directly. Look specifically for language like "Your free plan account does not get charged" or "Credits cover your free plan costs" — this is the definitive statement of whether real charges are happening.

4. If on a free credits plan, find and record the exact remaining credit balance and remaining days until expiration, both shown on the same Billing home page. Also record the plan end date and what happens at it. On the current Free plan, AWS ends the plan six months after the account is opened or when the credits run out, whichever comes first, and then closes the account; the plan cannot be extended, and the account can be recovered by upgrading to a Paid plan within about 90 days, after which AWS erases the account and its content. Accounts opened before 15 July 2025 may still be on the older Free Tier model, so confirm in the Billing console which one applies.

5. Document all three numbers (Budget ActualSpend, Cost Explorer per-service total, Billing home page real-charge status) together, so the discrepancy itself is understood and not mistaken for a bug or a new problem each time it is checked.

6. Set a concrete, specific follow-up trigger — for example, revisit this check when credits drop below a chosen threshold or days remaining drops below a chosen threshold — rather than leaving cost monitoring as a vague ongoing worry.

## Guardrail Check

Never conclude "this is definitely free, no action needed" based on a single data source alone — always cross-check at least two of the three sources in this playbook before reporting a final answer to a client or to yourself. If any of the three sources are unreachable due to a permissions gap, request the specific missing permission rather than guessing based on partial data.

## Reference Implementation

See github.com/SwitchhToDevOpsIn90/devops-journey, Session 18, which describes a case where Budget showed $8.28 ActualSpend, Cost Explorer showed $0.00 real per-service cost, and the Billing home page confirmed zero actual charges because $131.58 of free plan credits remained. Checked in this review: `session-logs/session18-aws-cost-management.md` records a $5 monthly budget with email alerts, a Cost Explorer total of $0.00 and an opt-in to Cost Optimization Hub and Compute Optimizer, but it does not contain the $8.28 or $131.58 figures, so those two numbers are unverified here. Not seen: the Budget and Cost Explorer disagreement itself, or the "credits cover your free plan costs" wording.
