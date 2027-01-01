# GitLab CI + SonarQube + Kubernetes / OpenShift + ArgoCD Blueprint

[![CI](https://github.com/sarastack-dev/gitlab-ci-k8s-gitops-starter/actions/workflows/ci.yml/badge.svg)](https://github.com/sarastack-dev/gitlab-ci-k8s-gitops-starter/actions/workflows/ci.yml)

A minimal, production-ready CI/CD and GitOps reference template designed for engineering teams migrating off legacy CI tools (such as Atlassian Bamboo or Jenkins) onto **GitLab CI**, **SonarQube**, **Kubernetes / OpenShift**, and **ArgoCD**.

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
- **OpenShift & K8s Restricted SCC Ready:** Multi-stage Dockerfiles grant `GID 0` permissions and avoid hardcoded root paths; `k8s/deployment.yaml` enforces `runAsNonRoot: true`, `readOnlyRootFilesystem: true`, dropped Linux capabilities, and zero-downtime `RollingUpdate` (`maxUnavailable: 0`).
- **Quality Gate Integration:** `sonar-project.properties` and CI jobs pass XML coverage reports (Python `coverage.xml` or Java JaCoCo) and enforce `sonar.qualitygate.wait=true`.
- **Declarative GitOps Delivery:** `argocd/application.yaml` enables automated pruning, self-healing, and exponential backoff retries.

## Repository Layout

    .
    |-- .gitlab-ci.yml                     # Python FastAPI 4-stage pipeline (test -> SonarQube -> Kaniko -> GitOps)
    |-- sonar-project.properties           # SonarQube scanner & quality gate configuration
    |-- app/
    |   |-- Dockerfile                     # Multi-stage, non-root, OpenShift-compatible Python image
    |   |-- main.py                        # FastAPI service with /healthz & /readyz endpoints
    |   |-- test_main.py                   # Pytest suite
    |   `-- requirements.txt
    |-- examples/
    |   `-- java-maven/
    |       |-- .gitlab-ci.yml             # Java 21 / Maven + JaCoCo + SonarQube + Kaniko + GitOps pipeline
    |       `-- Dockerfile                 # Temurin 21 JRE Alpine (non-root, OpenShift GID 0, container-aware JVM)
    |-- docs/
    |   `-- bamboo-to-gitlab-migration.md  # Practical Atlassian Bamboo / Bitbucket -> GitLab CI + ArgoCD playbook
    |-- k8s/
    |   |-- deployment.yaml                # Hardened Deployment (probes, limits, restricted securityContext)
    |   `-- service.yaml                   # ClusterIP Service
    |-- argocd/
    |   `-- application.yaml               # ArgoCD Application manifest (automated sync + selfHeal)
    `-- .github/workflows/ci.yml           # Automated pytest, YAML validation & Docker build verification
