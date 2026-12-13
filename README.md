# VirtualBox Linux VM Dockerized ONNX Pipeline for Credit Card Fraud Detection

**Course:** CPE180 - E01 (Cloud AI and MLOps)  
**Instructor:** Engr. Dionis A. Padilla  
**Group Members:**  
- Simon Dominguez (`202301178`) — Lead MLOps Engineer & QA/Observability Lead  
- Razec Biocarles (`2023104480`) — Data/Training Lead & Backend API Developer  

## Overview
End-to-end MLOps inference pipeline decoupling offline Scikit-Learn preprocessing and ONNX serialization (Windows 11 / Ubuntu WSL2) from a containerized FastAPI + ONNX Runtime microservice hosted on a headless Ubuntu Server 24.04 LTS VirtualBox VM.

## Target SLAs
- **p95 Latency:** <= 100 ms
- **Holdout Accuracy:** >= 90.0%
- **ONNX Model Size:** <= 100 MB
- **Container Memory Cap:** <= 512 MB
- **Sustained Throughput:** >= 15 req/s
## Dataset Location

The complete credit card fraud detection dataset is stored in the group's Google Drive under 04_Dataset.

The dataset is not included in this GitHub repository because of its file size.
