# Industry-Level GitOps EKS Internal Developer Platform (IDP)

This repository demonstrates an industry-standard GitOps and MLOps architecture using **ArgoCD** on **Amazon EKS**.

## 🌟 Architecture Overview

The repository is strictly separated into two domains: the application source code itself, and the Kubernetes GitOps configurations used to deploy it.

1. **Application Source (`src/`)**: A modular FastAPI machine learning inference service.
2. **GitOps Configurations (`gitops/`)**: Pure declarative Kubernetes YAMLs managed via **Kustomize**, enabling distinct `dev` and `prod` environments from a single base configuration.

## 📂 Project Structure

```text
gitops-idp-eks/
├── src/                          # Application Source Code
│   ├── main.py                   # FastAPI ML Inference service
│   ├── requirements.txt
│   └── Dockerfile
├── gitops/                       # GitOps Deployment Manifests
│   ├── bootstrap/
│   │   └── root-app.yaml         # ArgoCD App-of-Apps entrypoint
│   └── apps/
│       └── ml-api/               # The Machine Learning API App
│           ├── base/             # Base deployments and services
│           └── overlays/         # Environment specific configurations
│               ├── dev/          # Patches for Development
│               └── prod/         # Patches for Production
```

## 🚀 The GitOps Workflow

This setup utilizes the **App-of-Apps** pattern.
1. Developers modify the `src/` directory and merge to `main`.
2. A CI/CD Pipeline (e.g., GitHub Actions) builds the Docker image defined in `src/Dockerfile` and pushes it to a container registry.
3. The CI pipeline then automatically updates the image tag in the `gitops/` manifests.
4. **ArgoCD**, running inside the EKS cluster, detects this change on `main` and immediately syncs the state of the cluster with this Git repository.

### Benefits of this Approach
- **No `kubectl apply`**: Developers never directly interact with the cluster, maximizing security.
- **Auditability**: Every infrastructure change is recorded in Git.
- **Instant Recovery**: If the cluster goes down, applying `gitops/bootstrap/root-app.yaml` to a new cluster will redeploy everything from scratch.

## 🚢 Getting Started
1. Push this repository to GitHub.
2. Install ArgoCD on your EKS cluster.
3. Apply the bootstrap configuration:
   ```bash
   kubectl apply -f gitops/bootstrap/root-app.yaml
   ```
4. ArgoCD will automatically read the Kustomize overlays and deploy both `dev` and `prod` instances of the application.
