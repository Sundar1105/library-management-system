from flask import Blueprint, render_template, request, redirect, url_for, session, flash, send_from_directory
from datetime import datetime

from app import db
from app.models import Student, Book, Feedback, StudentActivity
from app.utils import is_library_open, login_required

student_bp = Blueprint('student', __name__)

@student_bp.route('/student/login', methods=['GET', 'POST'])
def student_login():
    if not is_library_open():
        return render_template('student_login.html', library_closed=True)
    
    if request.method == 'POST':
        user_id = request.form.get('user_id')
        password = request.form.get('password')
        
        student = Student.query.filter_by(user_id=user_id).first()
        
        if student and check_password_hash(student.password, password):
            session['temp_user_id'] = user_id
            session['temp_student_id'] = student.id
            return redirect(url_for('student.scan_barcode_login'))
        else:
            flash('Invalid User ID or Password', 'error')
    
    return render_template('student_login.html', library_closed=False)

@student_bp.route('/student/scan_login')
def scan_barcode_login():
    return render_template('student_scan.html', mode='login')

@student_bp.route('/student/scan_logout')
@login_required('student')
def scan_barcode_logout():
    return render_template('student_scan.html', mode='logout')

@student_bp.route('/student/dashboard')
@login_required('student')
def student_dashboard():
    if not is_library_open():
        session.clear()
        return redirect(url_for('student.student_login'))
    
    student_id = session.get('user_id')
    student = Student.query.get(student_id)
    books = Book.query.all()
    
    return render_template('student_dashboard.html', student=student, books=books)

@student_bp.route('/student/book/<filename>')
@login_required('student')
def view_book(filename):
    if not is_library_open():
        session.clear()
        return redirect(url_for('student.student_login'))
    
    return send_from_directory(current_app.config['BOOK_FOLDER'], filename)

@student_bp.route('/student/feedback', methods=['GET', 'POST'])
@login_required('student')
def student_feedback():
    if not is_library_open():
        session.clear()
        return redirect(url_for('student.student_login'))
    
    if request.method == 'POST':
        message = request.form.get('message')
        student_id = session.get('user_id')
        
        if message:
            feedback = Feedback(
                student_id=student_id,
                message=message
            )
            db.session.add(feedback)
            db.session.commit()
            flash('Feedback submitted successfully!', 'success')
            return redirect(url_for('student.student_dashboard'))
    
    return render_template('student_feedback.html')

@student_bp.route('/student/logout')
def student_logout():
    session.clear()
    return redirect(url_for('student.student_login'))