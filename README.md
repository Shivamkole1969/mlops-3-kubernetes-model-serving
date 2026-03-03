# Kubernetes Scalable Model Serving

## 🌟 STAR Summary

- **Situation:** A proof-of-concept AI model experienced huge spikes in inference requests (batch inference and real-time). Local servers crashed under the load, and single-instance deployments could not maintain high-availability or scale cost-effectively.
- **Task:** Transition a machine learning model into a robust API, containerize the required environment, and deploy it onto a managed Kubernetes cluster (`EKS`/`GKE`/`AKS`) to handle horizontal scaling dynamically based on traffic.
- **Action:** 
  1. **API Development & Packaging:** Wrapped the inference logic inside an asynchronous **FastAPI** application and isolated dependencies using **Docker**.
  2. **Container Orchestration:** Authored declarative **Kubernetes (K8s)** manifest files (`YAML`) for Deployments and Services.
  3. **High-Availability Configuration:** Configured a minimum of 3 Replicas spanning multiple nodes. Implemented Liveness and Readiness probes to ensure zero-downtime rolling updates, and strictly managed computational resource requests/limits (`cpu`, `memory`) to adhere to cloud MLOps best practices around cost governance.
- **Result:** Delivered a scalable API capable of handling concurrent batch inference operations with automatic load-balancing. Mitigated systemic failures—transforming a static script into an enterprise-grade, highly-available production ML system.

## 🛠 Tech Stack Used (MLOps Alignment)
*   **API Framework:** Python (FastAPI, Uvicorn)
*   **Containerization:** Docker
*   **Orchestration:** Kubernetes (K8s) Deployments & Services
*   **Cloud Concepts:** Managed Kubernetes (GKE, AKS), Load Balancing

## 🚀 How to Run Locally (via minikube/Docker Desktop)

1. Build the Docker container locally:
   ```bash
   docker build -t mlops-serving:latest .
   ```
2. Apply the Kubernetes Deployment and Service:
   ```bash
   kubectl apply -f k8s/deployment.yaml
   ```
3. Check the Pods' status and the assigned LoadBalancer IP:
   ```bash
   kubectl get pods
   kubectl get svc ml-serving-service
   ```
4. Query the API (Example):
   ```bash
   curl -X POST "http://localhost/predict" -H "Content-Type: application/json" -d '{"features": [1.0, 2.5, 3.1, 4.0]}'
   ```
