# ⚡ Quick Start: Zero to Hero

This guide will help you get the **Oral Ulcer Tracker** running on your local machine in less than 5 minutes.

## 📋 Prerequisites

1.  **Python 3.8+** installed.
2.  **Git** installed.
3.  **Internet connection** (to download model).

---

## 🏃‍♂️ Step-by-Step Setup

### 1. Clone & Enter Repository
```bash
git clone https://github.com/sidhvik17/oral-ulcer-tracker.git
cd oral-ulcer-tracker
```

### 2. 📥 Download AI Model (Crucial!)
The AI model is too large for GitHub. You **must** download it manually.
*   **Link**: [Download HF_UNet.pth](https://drive.google.com/file/d/1iGObNHmy874DxFxVV3EAhBFzy4_6oPsF/view?usp=sharing)
*   **Action**: Move the downloaded file into the `models/` folder.
*   *Result*: You should have `oral-ulcer-tracker/models/HF_UNet.pth`.

### 3. Install Dependencies
```bash
pip install -r backend/requirements.txt
```

### 4. 🚀 Launch the System
```bash
python backend/app.py
```

### 5. Access the App
Open your browser and navigate to:
👉 **http://localhost:5000**

---

## 🧪 Demo Script (For Presentation)

Follow these steps to demonstrate the system's capabilities:

1.  **Register a User**:
    *   Click **Get Started**.
    *   Sign up with `demo_user` / `password123`.

2.  **Create a Session**:
    *   Dashboard -> **Start New Session**.
    *   Name: "Patient A - Week 1".

3.  **Upload Image 1 (Baseline)**:
    *   Select "Patient A - Week 1".
    *   Upload an ulcer image.
    *   **Show**: The AI automatically detects the ulcer area (e.g., "Coverage: 12%").

4.  **Upload Image 2 (Healing)**:
    *   Upload a second image (different one).
    *   **Show**: The system calculates a **Healing Score** (e.g., "Healing: +15%").
    *   Start a discussion on how this quantitative data helps doctors.

5.  **View Progress**:
    *   Click **View Progress**.
    *   Show the **Healing Chart** visualizing the recovery trend.

---

## 🆘 Troubleshooting

*   **"Model not found" error**: Did you put `HF_UNet.pth` in the `models/` folder?
*   **"Port already in use"**: Another app is using port 5000. Kill it or restart your PC.
