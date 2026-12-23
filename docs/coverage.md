# Coverage map

What CloudCrewAI covers, and how well each part is evidenced. `tools/check-coverage.py` checks this table against the playbooks in CI, so it cannot drift.

Status values:
- **proven**: the playbook cites a real session run (named in Evidence) that exists in the devops-journey repository.
- **partial**: a real artefact exists, but its run was not seen (named in Evidence).
- **practice**: a team-operating practice, not yet exercised in a real session.
- **guidance**: advice checked against official documentation only; the playbook says "Not yet proven in this project".
- **none**: no playbook yet; Evidence says where it is planned.

"Session logs" means a written log exists in devops-journey `session-logs/`. "Commits only" means the claims rest on commits and pipeline files, with no log of what was seen in the terminal.

| Area | Topic | Playbook | Status | Evidence |
|---|---|---|---|---|
| Containers | Docker images, multi-stage builds, security | docker-containerization.md | proven | Session 21; Session 22; Session 26 (session logs) |
| Containers | Docker Compose, volumes, restart policy | docker-compose-orchestration.md | proven | Session 24; Session 25 (session logs) |
| Containers | Registry (ECR) push and pull | container-registry-deployment.md | proven | Session 23 (session log) |
| Kubernetes | Core objects and networking | kubernetes-core-and-networking.md | proven | Session 31; Session 32; Session 33 (session logs) |
| Kubernetes | Persistent storage | kubernetes-persistent-storage.md | proven | Session 36 (session log) |
| Kubernetes | EKS setup, operation and teardown | eks-cluster-setup.md | proven | Session 34; Session 35; Session 36 (session logs) |
| Kubernetes | Helm packaging and releases | helm-chart-packaging-and-releases.md | proven | Session 37; Session 38 (session logs) |
| CI/CD | Jenkins setup and security | jenkins-ci-setup-and-security.md | proven | Session 39 (session log); Session 40 (commits only); Session 41 (commits only) |
| CI/CD | Jenkins pipelines as code | jenkins-pipelines-as-code.md | proven | Session 40 (commits only); Session 41 (commits only) |
| CI/CD | Jenkins Docker build and ECR push | jenkins-docker-build-and-ecr-push.md | proven | Session 41 (commits only) |
| CI/CD | GitHub Actions CI and required checks | github-actions-ci-and-required-checks.md | proven | Session 42 (commits only) |
| CI/CD | GitHub Actions secure CI pipeline | github-actions-secure-ci-pipeline.md | proven | Session 43 (commits only); Session 44 (session log) |
| CI/CD | GitHub Actions OIDC deploy to EKS | github-actions-oidc-deploy-to-eks.md | proven | Session 44; Session 49 (session logs) |
| CI/CD | Jenkins and GitHub Actions on one digest | jenkins-and-github-actions-one-digest-pipeline.md | proven | Session 45; Session 49 (session logs) |
| CI/CD | Git branch protection | git-branch-protection.md | proven | Session 27 (session log) |
| CI/CD | Package pinning and safe upgrades | package-pinning-safe-upgrades.md | proven | Session 20 (session log) |
| CI/CD | GitOps auto-sync (cron pull script) | gitops-auto-sync.md | partial | Session 15: the script was read, its schedule firing was not seen, no session log |
| Security | CI security gates and supply chain | ci-security-gates-and-supply-chain.md | proven | Session 46; Session 48 (session logs) |
| Security | Secrets incident response | secrets-incident-response.md | proven | Session 19 (session log) |
| Security | Server hardening | server-hardening.md | proven | Session 17 (session log) |
| Cost | Read-only cloud waste audit | read-only-cloud-waste-audit.md | proven | Session 47 (session log) |
| Cost | Cloud cost optimization | cloud-cost-optimization.md | proven | Session 23; Session 28 (session logs) |
| Cost | Free tier verification | free-tier-verification.md | proven | Session 18 (session log) |
| Cost | Free plan end of life and account closure | free-plan-end-of-life.md | guidance | Plan lifecycle facts from AWS documentation; the sequence has not been run |
| Operations | Bounded demo provisioning | bounded-demo-provisioning.md | proven | Session 30 (session log) |
| Operations | Decommission and data deletion | decommission-and-data-deletion.md | proven | Session 36 (session log) |
| Operations | Server monitoring | setup-server-monitoring.md | partial | ServerWatch README and scripts exist; alarm and schedule runs were not seen, no session log |
| Infrastructure as code | Terraform provisioning | terraform-infrastructure.md | guidance | No Terraform run in this project |
| Data and AI | Natural-language SQL chatbot | ai-sql-chatbot.md | guidance | No build recorded in this project |
| Architecture | Architecture decision records | architecture-decision-records.md | proven | Session 28 (session log) |
| Team practice | Client onboarding | client-onboarding.md | practice | Not yet exercised in a real session |
| Team practice | Customer communication and post-incident reports | customer-communication-and-postmortems.md | practice | Not yet exercised in a real session |
| Team practice | Documentation standards | documentation-standards.md | practice | Not yet exercised in a real session |
| Team practice | Environment discovery | environment-discovery.md | practice | Not yet exercised in a real session |
| Team practice | Offboarding and identity cleanup | offboarding-and-identity-cleanup.md | practice | Not yet exercised on a real client account |
| Team practice | Production incident response | production-incident-response.md | practice | Not yet exercised in a real session |
| Team practice | Project coordination | project-coordination.md | practice | Not yet exercised in a real session |
| Team practice | Release management | release-management.md | practice | Not yet exercised in a real session |
| Team practice | Testing and QA | testing-and-qa.md | practice | Not yet exercised in a real session |
| Kubernetes | GitOps with ArgoCD | - | none | Planned: Sessions 50 to 52 |
| Data | Database operations: backups, restores, migrations | - | none | Planned: Sessions 53 to 55 |
| Kubernetes | Workload reliability, RBAC, NetworkPolicy, ingress and DNS | - | none | Planned: Sessions 56 to 58 |
| Infrastructure as code | Terraform at scale and disaster recovery runbooks | - | none | Planned: Sessions 61 to 67 |
| Infrastructure as code | Configuration management (Ansible) | - | none | Planned: Sessions 68 to 71 |
| Observability | Prometheus, Grafana, logging, SLOs | - | none | Planned: Sessions 72 to 75 |
| Security | DevSecOps, compliance, secrets management, zero trust | - | none | Planned: Sessions 76 to 80 |
| AIOps | Anomaly detection and automated remediation | - | none | Planned: Sessions 81 to 85 |
| Other clouds | Azure and GCP | - | none | Not scheduled on the roadmap |
