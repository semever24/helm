# Helm-Based Kubernetes Deployment

This repository contains Helm charts and CI/CD workflows used to deploy a containerized application to Kubernetes clusters across Dev, QA and Prod environments.

The project demonstrates how Helm simplifies Kubernetes deployments by using reusable templates, environment-specific configurations and controlled promotion strategies.

---

## 📌 Project Overview

- Docker image is built using GitHub Actions CI pipeline
- Image is pushed to Docker Hub
- Helm charts manage Kubernetes resources
- Image tags are promoted from Dev → QA → Prod
- Reviewer approval required before QA and Prod promotion
- GitOps-based deployment using ArgoCD
- Live health and sync status monitored via ArgoCD

---

## 🚀 CI/CD Flow

1. Code pushed to GitHub repository
2. GitHub Actions builds Docker image
3. Docker image pushed to Docker Hub
4. Dev image tag deployed to Dev environment
5. Reviewer approval before promotion
6. Image tag promoted to QA
7. QA image tag promoted to Prod after validation
8. ArgoCD syncs Helm charts to Kubernetes clusters

---

## 🌟 Key Benefits of Helm

- Simplifies Kubernetes YAML management
- Reusable and parameterized templates
- Environment-specific configurations
- Versioned releases and easy rollbacks
- Seamless integration with CI/CD and GitOps

---

## 🛠 Tech Stack

- Kubernetes
- Helm
- Docker
- GitHub Actions
- ArgoCD
- Amazon EKS
- GitOps

---

## 📄 License

This project is for learning and demonstration purposes.
