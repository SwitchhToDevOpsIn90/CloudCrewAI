# Roadmap

The long-term goal and milestones are in docs/vision.md.

This framework grows alongside a public 90-session DevOps learning journey. Each playbook is added once the underlying skill is learned and genuinely proven — not every session produces a new playbook, only those with a genuinely new, reusable pattern. A small number of foundational team-operating playbooks (client onboarding, testing/QA, documentation, release management, production incident response, project coordination, environment discovery) were added directly, representing standard practice for a complete team rather than requiring a specific triggering session.

## Complete — 39 Playbooks

1. Client onboarding — starting a real engagement
2. Project coordination — ongoing status, scope-change handling
3. Architecture decision records — structured technical decision-making
4. Environment discovery — safely engaging an unfamiliar existing system (FDE-readiness)
5. Server monitoring — health checks, alerts, dashboards
6. GitOps auto-sync — automatic deployment on new commits
7. Server hardening — SSH, firewall, brute-force protection
8. Terraform infrastructure — safe, plan-reviewed provisioning
9. Docker containerization — secure, cache-optimized builds
10. Docker Compose orchestration — multi-service, tested persistence and healthchecks
11. Container registry deployment — ECR, cross-machine deployment, architecture mismatches
12. Cloud cost optimization — anomaly detection, rightsizing, known escalation traps
13. Free Tier and cost verification — cross-checking real vs. estimated spend
14. Secrets incident response — the general pattern for any exposed credential
15. Package pinning & safe upgrades — protecting critical versions, safe reboots
16. Git branch protection — PR workflow, solo vs. team configuration
17. Bounded demo provisioning — safe, cost-capped temporary cloud demos
18. Testing and QA — unit, integration, end-to-end, coverage discipline
19. Documentation standards — README, runbooks, architecture docs, changelogs
20. Release management & rollback — versioning, staging, practiced rollback
21. Production incident response — triage and diagnosis, routing to the right specific playbook
22. AI SQL chatbot — natural language to SQL, safely read-only scoped
23. Kubernetes core and networking — objects, self-healing, services, ingress, Secrets
24. EKS cluster setup — permissions, Free Tier node types, multi-resource teardown verification
25. Kubernetes persistent storage — PVC/PV, StatefulSets, reclaim policy, EBS-aware teardown
26. Helm chart packaging and releases — values overrides, revisions, rollback, automatic rollback on failure, custom templates, checksum rollout, per-environment values, Kustomize comparison, named templates, required, values schema, release inspection
27. Customer communication and post-incident reports — honest drafts, no unverified causes or promises
28. Decommissioning and data deletion — authority, inventory, backup decision, exact-resource approval, ordered deletion
29. Offboarding and identity cleanup — departed engineer IAM user, keys and buckets: contain first, exact-resource approval, verified deletion
30. Jenkins CI setup and security — loopback-only UI, pinned versions, agents with controller at 0 executors, matrix security, polling trigger, backup, no Docker socket
31. Jenkins pipelines as code — Jenkinsfile from Git, labelled agent with Dockerfile toolchain, test gate proven by a deliberate failure, restart recovery
32. Jenkins Docker builds and ECR push — isolated Docker engine (no host socket), scoped push credential, throwaway Docker config, registry read-back, teardown with proof
33. GitHub Actions CI and required checks — SHA-pinned actions, least-privilege workflow, required check enforced on administrators, path-filter trap
34. GitHub Actions secure CI pipeline — parallel jobs and matrix, image built once and scanned, one always-reporting gate, hash-locked dependencies, tag-plus-digest base pin, Dependabot
35. GitHub Actions OIDC deploy to EKS — no stored keys, trust policy pinned to repo and environment, approval gate, deploy by digest, namespace-boxed identity, teardown sweep
36. Jenkins and GitHub Actions on one digest — build in one tool and deploy in another with only the digest handed over, one shared deploy action, a deployer that distrusts its caller, scoped temporary credentials with an expiry in the trust policy, a scheduled production scanner, and credential cleanup checked by kind
37. CI security gates and supply chain — audited deploy identity and separate administrator, secret gate, code and configuration scanning, SBOM, keyless signing, tag immutability with a push step that survives it, SHA pinning, workflow linting, CODEOWNERS, a scheduled scan with no cloud dependency
38. Read-only cloud waste audit — a dedicated read-only role instead of widening the everyday user, nine idle-resource checks with paginators and errors turned into data, a report that labels what it did not measure and prints the regions it scanned, stub-based tests with no cloud account, and the same lockfile, CI job and dependency-bot entry as the application (Session 47).
39. Free plan end of life — dated decision before an AWS Free plan account closes, inventory, verified exports before expiry, pipelines switched off cleanly (guidance: not yet run)

## Planned — Playbooks Mapped to the Curriculum

Each playbook is written only after the matching session is done with real output, so it is labelled proven. Session numbers follow the master plan (v2).

| Sessions | Topic | Planned playbook |
|---|---|---|
| 39-41 | Jenkins setup, pipelines, Docker integration | Setup and security (Session 39), pipelines as code (Session 40) and Docker builds with ECR push (Session 41) done |
| 42-44 | GitHub Actions CI and CD, OIDC to AWS | CI with required checks (Session 42), the full pipeline (Session 43) and keyless OIDC deployment to EKS (Session 44) done |
| 45 | Full CI/CD integration (Jenkins, GitHub Actions, GitLab compared) | Jenkins and GitHub Actions on one digest done |
| 46 | Pipeline security and secrets | CI security gates and supply chain done |
| 47 | Python for DevOps, Boto3 | Read-only cloud waste audit done |
| 45-49 | Python automation, DeployBot project | Pipeline verification and rollback in CI/CD |
| 49 | DeployBot complete (live EKS, rollback, auto-undo, keyless Jenkins) | Folded into playbook 36 |
| 50-52 | ArgoCD and GitOps for Kubernetes | Kubernetes GitOps with ArgoCD |
| 53-55 | RDS and databases, microservices | Database operations: backups, restores, migrations |
| 56-58 | Autoscaling, RBAC, load balancer and DNS | Workload reliability, Kubernetes RBAC and NetworkPolicy, ingress and DNS |
| 61-67 | Terraform, multi-cloud DR | Terraform at scale; disaster recovery runbooks |
| 68-71 | Ansible, DR runbooks | Configuration management |
| 72-75 | Prometheus, Grafana, logging, SLOs | Full observability stack |
| 76-80 | DevSecOps, compliance, secrets, zero trust | Security pipeline; secrets management; zero trust |
| 81-85 | AIOps | Anomaly detection and automated remediation |

Standing rule: a playbook that touches deletion, security or production gets a guardrail check and a verifier test before it is called done.

