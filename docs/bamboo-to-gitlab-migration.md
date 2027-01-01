# Migrating Atlassian Bamboo & Bitbucket Pipelines to GitLab CI + ArgoCD

A practical migration checklist used to move legacy Java and Python services off Bamboo build/deploy plans into reproducible GitLab CI + GitOps pipelines with minimal downtime.

## 1. Concept Mapping (Bamboo -> GitLab CI / GitOps)

| Bamboo / Bitbucket | GitLab CI + ArgoCD Equivalent | Notes |
| :--- | :--- | :--- |
| Build Plan & Stages | `.gitlab-ci.yml` (`stages:` + `needs:` DAG) | Replaces UI-configured steps with versioned YAML in-repo |
| Plan / Global Variables | GitLab CI/CD Variables (Protected & Masked) | Scope secrets by environment (`staging`, `production`) |
| Shared Artifacts | `artifacts:` + `expire_in:` | Pass built JARs and JaCoCo/JUnit XML reports to SonarQube & build stages |
| Bamboo Agents (Docker/Local) | Kubernetes / OpenShift GitLab Runners + Kaniko | Eliminates privileged Docker-in-Docker and static build servers |
| Deployment Projects | GitOps tag bump + ArgoCD `Application` | Separates CI (image build) from CD (declarative cluster reconciliation) |
| SonarQube Bamboo Task | `sonarqube-gate` job (`sonar.qualitygate.wait=true`) | Blocks merges and releases automatically on quality gate failure |

## 2. Zero-Downtime Migration Sequence

1. **Audit & Inventory:** Export Bamboo Specs (YAML/Java), list agent capabilities (JDK/Python versions, Maven settings, internal Nexus/Artifactory mirrors), and catalog all masked credentials.
2. **Shadow Pipeline First:** Add `.gitlab-ci.yml` running build, unit tests, and SonarQube in parallel while Bamboo still owns production deploys. Compare artifact checksums and test counts.
3. **Rootless Image Parity:** Switch container builds to Kaniko with non-root users and OpenShift-compatible `GID 0` permissions; verify health/readiness probes in staging.
4. **Cutover to GitOps:** Point ArgoCD at the `k8s/` manifests with `prune: true` and `selfHeal: true`, freeze Bamboo deployment plans, and validate automated rollback via `git revert`.
5. **Decommission:** Archive legacy Bamboo plans and rotate migrated repository/registry tokens.
