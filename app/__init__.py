from flask import Flask, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from config import Config

db = SQLAlchemy()

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    # Initialize extensions
    db.init_app(app)
    
    # Create upload directories
    import os
    for folder in [app.config['UPLOAD_FOLDER'], app.config['BOOK_FOLDER'], app.config['BARCODE_FOLDER']]:
        os.makedirs(folder, exist_ok=True)
    
    # Register blueprints
    from app.routes.teacher import teacher_bp
    from app.routes.student import student_bp
    from app.routes.api import api_bp
    
    app.register_blueprint(teacher_bp)
    app.register_blueprint(student_bp)
    app.register_blueprint(api_bp)
    
    # Main route
    @app.route('/')
    def index():
        return redirect(url_for('teacher.teacher_login'))
    
    # Static file serving
    @app.route('/static/<path:filename>')
    def static_files(filename):
        from flask import send_from_directory
        return send_from_directory('static', filename)
    
    return app