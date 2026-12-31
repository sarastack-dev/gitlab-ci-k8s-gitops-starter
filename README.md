# GitLab CI + SonarQube + Kubernetes / OpenShift + ArgoCD Blueprint

[![CI](https://github.com/sarastack-dev/gitlab-ci-k8s-gitops-starter/actions/workflows/ci.yml/badge.svg)]([https://github.com/sarastack-dev/gitlab-ci-k8s-gitops-starter/actions/workflows/ci.yml](https://github.com/sarastack-dev/gitlab-ci-k8s-gitops-starter/actions/workflows/ci.yml))

A minimal, production-ready CI/CD and GitOps reference template designed for engineering teams migrating off legacy CI tools (such as Bamboo or Jenkins) onto **GitLab CI**, **SonarQube**, **Kubernetes / OpenShift**, and **ArgoCD**.

## Pipeline Architecture

    Git Push -> GitLab CI (Unit Tests + Coverage)
                  |
                  v
           SonarQube Quality Gate (blocks merge/deploy on failure)
                  |
                  v
           Rootless Docker Build (Kaniko - no privileged DinD needed)
                  |
                  v
           GitOps Image Tag Bump (k8s/deployment.yaml)
                  |
                  v
           ArgoCD Auto-Sync (prune + self-heal) -> Kubernetes / OpenShift

## Key Production Details

- **Rootless Container Builds (Kaniko):** Safe to run on Kubernetes and OpenShift GitLab Runners without exposing the Docker socket or privileged DinD daemons.
- **OpenShift & K8s Restricted SCC Ready:** Multi-stage `Dockerfile` grants `GID 0` permissions and avoids hardcoded root paths; `k8s/deployment.yaml` enforces `runAsNonRoot: true`, `readOnlyRootFilesystem: true`, dropped Linux capabilities, and zero-downtime `RollingUpdate` (`maxUnavailable: 0`).
- **Quality Gate Integration:** `sonar-project.properties` + `.gitlab-ci.yml` pass XML coverage reports and enforce `sonar.qualitygate.wait=true`.
- **Declarative GitOps Delivery:** `argocd/application.yaml` enables automated pruning, self-healing, and exponential backoff retries.

## Repository Layout

    .
    |-- .gitlab-ci.yml             # 4-stage pipeline: test -> quality -> Kaniko build -> GitOps bump
    |-- sonar-project.properties   # SonarQube scanner & quality gate configuration
    |-- app/
    |   |-- Dockerfile             # Multi-stage, non-root, OpenShift-compatible image
    |   |-- main.py                # FastAPI service with /healthz & /readyz endpoints
    |   |-- test_main.py           # Pytest suite
    |   `-- requirements.txt
    |-- k8s/
    |   |-- deployment.yaml        # Hardened Deployment (probes, limits, restricted securityContext)
    |   `-- service.yaml           # ClusterIP Service
    |-- argocd/
    |   `-- application.yaml       # ArgoCD Application manifest (automated sync + selfHeal)
    `-- .github/workflows/ci.yml   # Automated pytest, YAML validation & Docker build verification

## Adapting for Java (Maven/Gradle) or Bitbucket/Bamboo Migrations

The same 4-stage structure swaps cleanly for Java services (replacing the `unit-test` job with `mvn verify sonar:sonar` and using a multi-stage Temurin JRE runtime image) and maps 1:1 from Atlassian Bamboo build/deploy plans into GitLab CI + ArgoCD.
