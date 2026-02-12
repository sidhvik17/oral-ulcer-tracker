# Use Python 3.9 as base image
FROM python:3.9-slim

# Set working directory
WORKDIR /app

# Install system dependencies required for OpenCV and other libs
RUN apt-get update && apt-get install -y \
    libgl1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

# Copy backend requirements first to leverage Docker cache
COPY backend/requirements.txt /app/backend/requirements.txt

# Install Python dependencies
RUN pip install --no-cache-dir -r /app/backend/requirements.txt

# Copy the rest of the application
COPY . /app

# Create necessary directories
RUN mkdir -p /app/uploads /app/database /app/models

# Set permissions for Hugging Face Spaces (user 1000)
RUN useradd -m -u 1000 user
RUN chown -R user:user /app
USER user

# Set environment variables
ENV PYTHONPATH=/app/backend
ENV FLASK_APP=backend/app.py

# Expose port 7860 (Hugging Face default)
EXPOSE 7860

# Command to run the application
CMD ["python", "backend/app.py"]
