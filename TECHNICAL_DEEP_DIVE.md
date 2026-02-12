# 🔬 Technical Deep Dive: Code & Architecture

This document provides a line-by-line and conceptual breakdown of the three critical components of the Oral Ulcer Tracker. Use this to answer "How does X work?" questions from mentors.

---

## 1. 🧠 `app.py` (The Backend Brain)

**Analogy**: Think of `app.py` as the **Receptionist & Coordinator** of a hospital. It receives patients (images), sends them to the specialist (AI model), and gives the results back to the patient.

### Key Responsibilities:
1.  **Server Initialization**: Starts the web server using **Flask**.
2.  **Model Loading**: Loads the heavy AI brain (`HF_UNet.pth`) *once* when the app starts, so it's ready for instant predictions.
3.  **API Routing**: Defines URL endpoints (like `/api/upload`) that the frontend can talk to.

### Code Breakdown:

```python
# 1. Imports
from flask import Flask...  # Web framework
import torch                # AI framework (PyTorch)
from models.hf_unet import load_model # Custom function to load our specific AI architecture

# 2. Application Factory (The Setup)
def create_app():
    app = Flask(__name__)   # Create the web app instance
    
    # 3. Database & CORS
    CORS(app)               # Security: Allows the frontend to talk to this backend
    db.init_app(app)        # Connect to SQLite database
    
    # 4. Model Loading (CRITICAL STEP)
    # We check if NVIDIA GPU is available ('cuda') or use CPU ('cpu')
    device = 'cuda' if torch.cuda.is_available() else 'cpu'
    
    # Load the structure (architecture) and weights (learned patterns)
    model = load_model(Config.MODEL_PATH, device)
    
    # 5. Serving Frontend
    @app.route('/')         # When user goes to homepage...
    def index():
        return send_from_directory(...) # Send the HTML file
```

---

## 2. 🤖 `HF_UNet.pth` (The Intelligence)

**Analogy**: This is the **Medical Encyclopedia** combined with the **Doctor's Experience**. It contains the mathematical patterns needed to recognize an ulcer.

### What is a `.pth` file?
*   It stands for **PyTorch**.
*   It is a binary file containing **Weights** (parameters).
*   Imagine a massive Excel sheet with millions of numbers. These numbers represent the "strength" of connections between neurons in the AI brain.

### Why `HF-UNet`? (The "Secret Sauce")
*   **Standard U-Net**: Good for general segmentation (like separating a car from a road).
*   **HF-UNet (High-order Focus U-Net)**:
    *   **Problem**: Oral ulcers have **fuzzy, irregular boundaries** that blend into the gum/lip.
    *   **Solution**: HF-UNet uses a mechanism called **"High-order Focus"**. It pays extra mathematical attention to the *edges* and *textures*, allowing it to draw a very precise line around the ulcer, even if the lighting is bad.

**Technical Spec for Mentors**:
*   **Input**: An image resized to `256x256` pixels (RGB).
*   **Output**: A "Mask" – a black & white image where White = Ulcer, Black = Background.

---

## 3. 🐳 `Dockerfile` (The Virtual Environment)

**Analogy**: This is a **Recipe** for building a clone of your computer. It ensures that if the code runs on your laptop, it will run *exactly the same way* on the cloud.

### Line-by-Line Explanation:

```dockerfile
# 1. Base Image
FROM python:3.9-slim
# Explanation: Start with a lightweight version of Linux that has Python 3.9 installed. 
# "Slim" means it strips out unnecessary tools to keep the file size small.

# 2. Install System Dependencies (The Tricky Part)
RUN apt-get update && apt-get install -y libgl1-mesa-glx ...
# Explanation: OpenCV (concept: image processing library) needs specific 
# graphics drivers to work on Linux. We install them here manually.

# 3. Copy Requirements
COPY backend/requirements.txt ...
# Explanation: Copy the list of Python libraries (Flask, Torch, etc.) needed.

# 4. Install Python Libraries
RUN pip install ...
# Explanation: Download and install all the libraries listed in requirements.txt.

# 5. User Permissions (Hugging Face Specific)
RUN useradd -m -u 1000 user
# Explanation: Cloud platforms don't like running code as "Root" (Administrator) 
# for security. We create a generic "user" to run the app safely.

# 6. Run the App
CMD ["python", "backend/app.py"]
# Explanation: The command to type into the terminal when the container starts.
```

### Why use Docker?
*   **Reproducibility**: "It works on my machine" is solved.
*   **Scalability**: You can spin up 100 copies of this container instantly.
*   **portability**: Runs on AWS, Google Cloud, Azure, or Hugging Face without code changes.
