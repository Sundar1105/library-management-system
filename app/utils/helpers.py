from datetime import datetime
from functools import wraps
from flask import session, redirect, url_for
from config import Config

def is_library_open():
    """Check if current time is before closing time"""
    current_time = datetime.now().time()
    return current_time < Config.LIBRARY_CLOSE_TIME

def login_required(role):
    """Decorator to check if user is logged in"""
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if 'user_id' not in session:
                if role == 'teacher':
                    return redirect(url_for('teacher.teacher_login'))
                else:
                    return redirect(url_for('student.student_login'))
            
            if role == 'teacher' and session.get('role') != 'teacher':
                return redirect(url_for('teacher.teacher_login'))
            
            if role == 'student' and session.get('role') != 'student':
                return redirect(url_for('student.student_login'))
            
            return f(*args, **kwargs)
        return decorated_function
    return decorator