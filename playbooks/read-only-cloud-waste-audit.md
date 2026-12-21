# Playbook: Read-Only Cloud Waste Audit

## WHY

Cloud bills grow from things nobody is looking at: a stopped server whose disk still bills, a leftover bucket, an unattached volume, a snapshot from a finished experiment. A person checking the console region by region misses things, and an audit script that runs with broad credentials is a risk of its own. A good audit has four properties. It can only read. It never crashes or goes silent when one call is denied. It says plainly what it did not measure, because an unknown printed as zero is worse than no answer. And it is tested without touching the account, so it can be trusted before it is run.

## WHAT This Playbook Delivers

A small Python tool (boto3) that lists idle or costly resources across chosen regions, a report that prices what it can and labels what it cannot, a dedicated read-only role that the tool assumes (no new access keys), tests that need no cloud account, and the same pipeline locks as the application code. The output is a list of questions for a human, never a list of things to delete.

## Prerequisites

An AWS account with an administrator identity that can create IAM roles (the everyday command-line user should not be able to), Python 3 with boto3 and pytest, and the repository gates from github-actions-secure-ci-pipeline.md. Read cloud-cost-optimization.md for how findings turn into savings and decommission-and-data-deletion.md before acting on any finding.

## Steps

1. Give the tool its own identity. Create a role that allows only Describe and List calls for the services being audited (in the lab: ec2 describe volumes, instances, addresses, snapshots and NAT gateways; elasticloadbalancing describe load balancers; eks list clusters; rds describe DB instances; s3 list buckets). The trust policy names one principal, the everyday user. Give that user one extra permission: sts:AssumeRole on that single role. Add a profile with `role_arn` and `source_profile`, so boto3 assumes the role and receives short-lived credentials. Prove it with `sts get-caller-identity` under that profile, which must return an assumed-role ARN. Do not widen the everyday user; when it was refused every EC2 read in the lab, that was the design working.

2. Keep the role's policy documents in the repository as JSON with an account-ID placeholder, so the role can be rebuilt. Then compare them with the live role in the console, because a file written from console steps can drift from the real policy. Add the role and its policies to the closure checklist for the account.

3. Choose checks by what bills while idle. The lab used nine: unattached volumes, stopped instances (the disk keeps billing), unassociated Elastic IPs, snapshots owned by the account (`OwnerIds=["self"]`, or the list fills with public snapshots), NAT gateways, load balancers, EKS clusters, RDS instances and S3 buckets. Write down what is not covered (classic load balancers, other services) so it is not mistaken for clean.

4. Write each check as a small function that takes a client and returns a list of plain dictionaries. Use a paginator for every list call, because a plain describe call silently stops at one page. Filter in the API (`Filters=[...]`), not in Python. Create one client per service per region and reuse it. S3 listing is global, so run it once, not once per region.

5. Turn errors into data. Wrap each check so a `ClientError` becomes `{"check": ..., "error": <code>}` in the report and the other checks still run. One denied permission must never hide eight results. Count errors separately from findings, and show them in the report. Know the limit: only `ClientError` is caught, so a network failure still stops the run.

6. Separate collecting from reporting. The collector prints JSON; the reporter reads it from a pipe. The reporter prices what it can (flat monthly list prices for Elastic IPs, NAT gateways, load balancers and EKS; per-gigabyte prices for volumes and snapshots) and labels what it cannot (a stopped instance reads "disk still bills, size not checked", a bucket reads "size not checked"). The total line says "from priced items only". Print the regions that were scanned, so "0 findings" can never be read as an answer for the whole account. Exit 1 when anything is found, so a pipeline can use it later. Prices are rough list prices; confirm real spend with free-tier-verification.md.

7. Test without the cloud. Use botocore's `Stubber` to queue the exact response each call should get and assert what the function returns. Cover every check, an access-denied turned into data, the multi-region loop (a global check runs once), and the reporter's arithmetic and its scanned-regions line. Fake keys named `test` are only there to build clients. In the lab, 13 tests ran in about half a second.

8. Hold the tool to the repository's own rules, as in ci-security-gates-and-supply-chain.md step 14: a hash-locked requirements file, a CI job that installs with `--require-hashes` and runs the tests, listed in the gate job's `needs`, and a dependency-bot entry for the folder. A new folder is invisible to the gates until all three exist.

9. Run it for real under the read-only profile and read every line. A finding is a question: is this still needed, who owns it, what does it cost. Record the answers in the project ledger. Anything that would be deleted goes through decommission-and-data-deletion.md with a named human approval. The audit tool itself never deletes, stops or changes anything.

## Guardrail Check

Never give the audit tool write permissions, and never widen the everyday user to make it work; give the tool its own role. Never print a zero for something that was not measured; say "not checked". Never report "0 findings" without the regions and checks that were covered. Never treat a finding as permission to delete: deletion needs a named human approval and a backup decision first. Never claim a policy file matches the live role until it has been compared. Never merge a tool that has not run its tests in the gate. Never put an account ID, a bucket name or an instance ID in a public file; use placeholders.

## Reference Implementation

See github.com/SwitchhToDevOpsIn90/devops-journey, Session 47 (log: `session-logs/session47-boto3-audit.md`, pull request 68, b82febb). The tool is `session47-boto3/` and was merged in pull requests 61 (ade9dc8, nine checks across two regions), 62 (523de0f, cost report with honest labels), 63 (3f30ced, a duplicated Dockerfile layer removed), 64 (90b680e, hash-locked requirements, a CI job in the gate, a dependency-bot entry) and 67 (19a9e9b, scanned-regions line, more tests, the policy JSON files). I read the tool, the reporter, the tests, the policy files and the log directly. Seen in pasted terminal output: 13 tests passed in 0.49 seconds, the audit ran under the read-only profile with 17 checks, 0 errors and 2 findings (one stopped t3.micro and one leftover bucket), the report ended with `scanned: eu-north-1, global, us-east-1`, and the new CI job passed in 14 to 16 seconds with the gate waiting for it. Taken from the session log, not seen as raw output: creation of the role and its trust and permission policies in the console, the `get-caller-identity` proof, and the first report printing $0.00 for the stopped instance before the labels were fixed. Not tested: the policy files against the live role, regions other than the two chosen, classic load balancers, disk size for stopped instances and bucket size (both unpriced), non-`ClientError` failures, and any run of the tool inside CI against a real account. Found afterwards by review: the tool ran for a day with no lockfile, no CI job and no dependency-bot entry; a duplicated Dockerfile line was merged because a changed-lines count off by one was not investigated. Still open: the account's Free plan ends about 10 January 2027, so the stopped instance and the bucket need an export-or-delete decision before then.
