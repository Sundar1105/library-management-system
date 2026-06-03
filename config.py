import os
from datetime import time

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'library_system_secret_key'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///database.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Upload folders
    UPLOAD_FOLDER = 'app/static/uploads'
    BOOK_FOLDER = 'app/static/books'
    BARCODE_FOLDER = 'app/static/barcodes'
    
    MAIL_SENDER = "your_email@gmail.com"        # Change this to your email
    MAIL_PASSWORD = "your_app_password"         # Change this to your app password
    
    # Library timings
    LIBRARY_CLOSE_TIME = time(18, 0)  # 5:00 PM
    
    # Host and port
    HOST = '127.0.0.1'
    PORT = 5000
    DEBUG = True