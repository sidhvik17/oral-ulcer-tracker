---
title: Oral Ulcer Tracker
emoji: 🏥
colorFrom: blue
colorTo: indigo
sdk: docker
pinned: false
app_port: 7860
---

# 🏥 AI-Based Oral Ulcer Healing Tracking System

[![Deploy on Spaces](https://huggingface.co/datasets/huggingface/badges/raw/main/deploy-on-spaces-sm.svg)](https://huggingface.co/spaces/sidhvik17/oral-ulcer-tracker)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![Powered by PyTorch](https://img.shields.io/badge/PyTorch-%23EE4C2C.svg?style=flat&logo=PyTorch&logoColor=white)](https://pytorch.org/)

A state-of-the-art web application leveraging Deep Learning (HF-UNet) to detect, segment, and track the healing progress of oral ulcers. Designed to provide patients with actionable insights and doctors with quantitative data.

---

## 🌟 Executive Summary

Oral ulcers are common but can be painful and indicative of underlying health issues. Monitoring them manually is subjective and error-prone. 

**This System Solves That By:**
1.  **Objectively measuring** ulcer size and healing percentage using AI.
2.  **Tracking progress** over time with visual charts.
3.  **Alerting users** if healing stalls or conditions worsen.
4.  **Providing a secure** digital health record for oral conditions.

---

## ✨ Key Features

### 🧠 Advanced AI Analysis
-   **HF-UNet Architecture**: Utilizes High-order Focus U-Net for precise segmentation of small, irregular ulcer boundaries.
-   **Real-time Inference**: Processes images in under 2 seconds.
-   **Auto-Calibration**: Calculates ulcer area in pixels and relative coverage.

### 📊 Smart Tracking Dashboard
-   **Time-Series Analysis**: Visualizes healing trends (Growth vs. Recovery).
-   **Session Management**: Track multiple ulcers independently.
-   **Visual History**: Side-by-side comparison of daily uploads.

### 🛡️ Secure & Private
-   **Encrypted Authentication**: Secure login/signup system.
-   **Private Data**: User data is isolated and protected.
-   **Local Processing**: Options for local deployment for maximum privacy.

---

## 🏗️ System Architecture

The application follows a modern **Client-Server Architecture** containerized for cloud deployment.

### **1. Frontend (Client)**
-   **Tech**: HTML5, CSS3 (Modern/Glassmorphism), Vanilla JavaScript.
-   **Role**: User interface, image upload, real-time chart rendering (Chart.js), API communication.

### **2. Backend (Server)**
-   **Tech**: Python (Flask), PyTorch, OpenCV, SQLite.
-   **Role**:
    -   **API Layer**: RESTful endpoints for frontend communication.
    -   **AI Engine**: Loads `HF_UNet` model, performs pre-processing (resize/normalize) and inference.
    -   **Business Logic**: Healing calculations, alert generation.
    -   **Data Layer**: Manages user sessions and image metadata in SQLite.

### **3. Deployment (DevOps)**
-   **Containerization**: Docker (Multi-stage build).
-   **Platform**: Hugging Face Spaces (or any Docker-compatible cloud).

---

## 🚀 Quick Start (Local)

**Prerequisite:** Download the model file [HF_UNet.pth](https://drive.google.com/file/d/1iGObNHmy874DxFxVV3EAhBFzy4_6oPsF/view?usp=sharing) and place it in the `models/` directory.

### using Docker (Recommended)
```bash
# Build the image
docker build -t ulcer-tracker .

# Run the container
docker run -p 7860:7860 ulcer-tracker
```
Access at `http://localhost:7860`

### using Python
```bash
# Install dependencies
pip install -r backend/requirements.txt

# Run server
python backend/app.py
```
Access at `http://localhost:5000`

---

## 📝 Model & Dataset Information

The AI model is trained on the **Autooral dataset**, a specialized medical imaging dataset for oral conditions.

-   **Model**: HF-UNet (High-order Focus  Interaction Network)
-   **Dataset**: Autooral (Oral Ulcer Segmentation Dataset)
-   **Input Resolution**: 256x256 RGB
-   **Output**: Binary Mask (Ulcer vs. Background)

**Credits:**
We gratefully acknowledge the authors of:
*   [HF-UNet-and-Autooral-dataset](https://github.com/wurenkai/HF-UNet-and-Autooral-dataset)
*   Paper: *A high-order focus interaction model and oral ulcer dataset for oral ulcer segmentation* (Scientific Reports, 2024).

---

## 🔮 Future Roadmap

-   [ ] **Mobile App**: React Native wrapper for iOS/Android.
-   [ ] **Doctor Portal**: Telemedicine features for remote diagnosis.
-   [ ] **Multi-Disease Support**: Detecting leukoplakia and other oral lesions.
-   [ ] **Cloud Sync**: Migration from SQLite to PostgreSQL for scale.

---

## 👥 Contributors

-   **Sidhvik** — *3rd B.Tech, Gokaraju Rangaraju Institute of Engineering and Technology* | *Lead Developer & AI Researcher*

