# ☁️ Deployment Guide: Cloud & DevOps

This document details how to deploy the **Oral Ulcer Tracker** to the cloud using **Docker** and **Hugging Face Spaces**.

---

## 🏗️ Deployment Architecture

We use a **Containerized Deployment** strategy:
1.  **Docker**: Packages the Operating System, Python environment, Dependencies, and Code into a single, portable unit.
2.  **Hugging Face Spaces**: A cloud platform that hosts Docker containers for free, optimized for AI applications.

---

## 🛠️ Step-by-Step Deployment

### Phase 1: Preparation (Already Done)
The project is already configured for deployment:
*   ✅ `Dockerfile` created (defines the environment).
*   ✅ `app.py` updated (serves static frontend files).
*   ✅ Frontend URLs made relative (works on any domain).

### Phase 2: Deploy to Hugging Face

1.  **Create Space**:
    *   Go to [Hugging Face Spaces](https://huggingface.co/new-space).
    *   **Name**: `oral-ulcer-tracker`.
    *   **SDK**: Select **Docker** (Crucial!).
    *   **Hardware**: **CPU Basic** (Free tier is sufficient).

2.  **Connect Code**:
    *   In the Space, go to **Settings** -> **GitHub Repo**.
    *   Enter: `https://github.com/sidhvik17/oral-ulcer-tracker`.
    *   This sets up **Continuous Deployment (CD)**: Any push to GitHub automatically updates the live site.

3.  **Upload Model (The "Missing Link")**:
    *   *Why?* The AI model (`HF_UNet.pth`) is 400MB and cannot stay on GitHub.
    *   **Action**: Go to your Space's **Files** tab -> **Add file** -> **Upload files**.
    *   Upload `HF_UNet.pth` into the `models/` folder.

4.  **Launch**:
    *   The system will build the Docker container (takes ~5 mins).
    *   Once "Running", your app is live at `https://huggingface.co/spaces/username/oral-ulcer-tracker`!

---

## 🐋 Docker Technical Details

For mentors asking about the `Dockerfile`:

```dockerfile
# 1. Base Image: Lightweight Python 3.9
FROM python:3.9-slim

# 2. System Deps: Libraries needed for OpenCV (Image processing)
RUN apt-get update && apt-get install -y libgl1-mesa-glx ...

# 3. Dependencies: Install python packages (Flask, Torch, etc.)
COPY backend/requirements.txt ...
RUN pip install ...

# 4. Security: Create a non-root user (Hugging Face Requirement)
RUN useradd -m -u 1000 user ...

# 5. Runtime: Expose functionality
CMD ["python", "backend/app.py"]
```
