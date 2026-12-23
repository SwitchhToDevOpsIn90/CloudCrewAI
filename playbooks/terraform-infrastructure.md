# Playbook: Terraform Infrastructure Provisioning

**Freshness:** evidence reviewed 2026-12-23 · versions stated: Terraform 1.11 or later · docs checked: 2026-12-23 (search-result excerpts, not full pages: HashiCorp S3 backend page and upgrade guide for locking; plan exit codes from a documentation mirror)

## WHY

Manually clicking through the AWS console to create resources is slow, error-prone, and leaves no record of exactly what was built or why. Infrastructure as Code makes every resource reproducible, version-controlled, and reviewable before it touches real infrastructure.

## WHAT This Playbook Delivers

A complete Terraform configuration provisioning a client's cloud infrastructure from a single command, with state tracked, changes previewable before applying, and the entire setup reproducible for disaster recovery or a second environment.

## Prerequisites

Terraform installed. AWS credentials configured with permissions scoped to exactly the resources this client's infrastructure requires. A remote state backend (an S3 bucket with versioning and encryption, and state locking) to prevent state corruption from concurrent runs. Use the S3 backend's own lock file (`use_lockfile = true`), which needs Terraform 1.11 or newer (introduced as experimental in 1.10); the DynamoDB lock table is deprecated and will be removed in a future minor version, so keep it only for older Terraform versions, or for the migration period when both can be set together.

## Steps

1. Set up the remote state backend first, before writing any resource definitions. State that only exists locally is a single point of failure.

2. Structure the configuration into logical files: provider and backend configuration, variables, the actual resources, and outputs. Never put everything in one giant file for anything beyond a trivial setup.

3. Write resource definitions matching exactly what the client needs, using variables for anything that will differ between environments (region, instance size, environment name).

4. Run a plan before every apply, without exception, and save it (`terraform plan -out=plan.tfplan`). The plan shows exactly what will change, be created, or be destroyed, before anything actually happens. Apply the saved file, not a fresh plan, so what was reviewed is what runs.

5. Review the plan output specifically for any destroy actions on resources that were not intentionally being replaced. An unexpected destroy in a plan is the single most common way Terraform causes real damage.

6. Apply only after the plan has been reviewed. Tag every resource with a client identifier and a management tag indicating it is Terraform-managed, so nobody accidentally hand-edits it later.

7. Commit the Terraform configuration to version control immediately, excluding the state file itself and any files containing credentials.

8. Treat the state file and every saved plan as secrets. State and plan files contain resource attributes in plain text, including initial database passwords and API tokens, and marking a variable `sensitive` only hides it from screen output. `terraform show -json` prints sensitive values in plain text, so the JSON that `tools/review-terraform-plan.py` reads must never be committed, pasted into a chat or kept in CI logs. Encrypt the state bucket, restrict who can read it, and keep `*.tfstate`, `*.tfstate.*` and `*.tfplan` out of version control.
9. Protect stateful resources (databases, volumes, buckets, keys) with `lifecycle { prevent_destroy = true }`. Terraform then rejects any plan that would destroy them. It does not protect the resource if its block is deleted from the configuration, so a deletion of such a block must be reviewed as a destroy. To stop managing a resource without destroying it, use a `removed` block with `destroy = false`.
10. Check for drift on a schedule. Run a plan against the live account with no code change; a plan that is not empty means someone changed infrastructure outside Terraform, or a provider changed its defaults. Investigate every difference and never apply it blindly. (`terraform plan -detailed-exitcode` is the usual way to make this machine-checkable: exit 0 means no changes, 1 means an error, 2 means changes are present. Exit 2 is not a failure, but a CI step that stops on any non-zero code will treat it as one, so catch the code explicitly. Not run in this project; the exit codes were read from a mirror of the plan documentation and from CI examples, not from HashiCorp's own page.)
11. Review AI-generated Terraform as untrusted input. Read it for what it adds beyond the request: wide IAM actions or resources, security groups open to the world, public buckets or databases, disabled encryption, hard-coded credentials, and resource replacement that causes downtime. Run `tools/review-terraform-plan.py` on the plan, and have a person read every destroy, replace and IAM line before apply.

## Guardrail Check

A plan showing any destroy action on a resource not being intentionally replaced requires human confirmation before applying, regardless of autonomy mode — this is exactly the kind of irreversible action the guardrails exist for. Never apply a plan you have not fully reviewed line by line. Never commit state, a saved plan or its JSON. Never remove a `prevent_destroy` setting in the same change that removes the resource it protects.

## Reference Implementation

See github.com/iam-veeramalla/terraform-zero-to-hero for foundational patterns. Client-specific implementations should follow this same file structure: providers, variables, main resources, outputs.

Not yet proven in this project: guidance only. Steps 8 to 11 and the locking note come from HashiCorp's own documentation (S3 backend, manage sensitive data, `terraform show`, resource lifecycle and `removed` block pages), seen as search-result excerpts on 23 December 2026 (not read as full pages), and from review of an AI-Terraform checklist; none of them was run here. No Terraform configuration or state file is in the devops-journey repository (a search for `.tf` files found none), the reference above is a third-party course repository, and the plan reviewer in `tools/` was tested on generated plans only (15 of 15), not on a real plan. Treat the steps as good practice until a real plan and apply are recorded here.
