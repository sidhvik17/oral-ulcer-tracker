"""
Flask application entry point for Oral Ulcer Tracking System
"""
from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
import torch
import os

from config import Config
from models.database import db
from models.hf_unet import load_model
from routes import auth_bp, upload_bp, tracking_bp, init_model


def create_app(config_class=Config):
    """Application factory"""
    app = Flask(__name__, static_folder='../frontend')
    app.config.from_object(config_class)
    
    # Initialize extensions
    CORS(app)
    db.init_app(app)
    
    # Register blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(upload_bp)
    app.register_blueprint(tracking_bp)
    
    # Create database tables
    with app.app_context():
        db.create_all()
        print("Database tables created successfully")
    
    # Load AI model
    device = 'cuda' if torch.cuda.is_available() else 'cpu'
    print(f"Loading HF-UNet model on {device}...")
    
    model = load_model(Config.MODEL_PATH, device)
    init_model(model, device)
    
    print(f"Model loaded successfully!")
    
    # Create upload directory if it doesn't exist
    os.makedirs(Config.UPLOAD_FOLDER, exist_ok=True)
    
    # Serve Frontend
    @app.route('/')
    def index():
        return send_from_directory(app.static_folder, 'index.html')

    @app.route('/<path:path>')
    def serve_static(path):
        return send_from_directory(app.static_folder, path)
    
    # Health check
    @app.route('/health')
    def health():
        return jsonify({'status': 'healthy'}), 200
    
    return app


if __name__ == '__main__':
    app = create_app()
    print("=" * 60)
    print("Oral Ulcer Healing Tracking System")
    print("=" * 60)
    print("Server starting on http://localhost:7860")
    print("API Documentation: http://localhost:7860/")
    print("=" * 60)
    app.run(debug=True, host='0.0.0.0', port=7860)
