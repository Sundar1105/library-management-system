from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
import os
from datetime import datetime

from app import db
from app.models import Teacher, Student, Book, StudentActivity, Feedback
from app.utils import is_library_open, login_required, generate_barcode, send_email

teacher_bp = Blueprint('teacher', __name__)

@teacher_bp.route('/teacher/login', methods=['GET', 'POST'])
def teacher_login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        teacher = Teacher.query.filter_by(email=email).first()
        
        if teacher and check_password_hash(teacher.password, password):
            session['user_id'] = teacher.id
            session['role'] = 'teacher'
            session['email'] = teacher.email
            return redirect(url_for('teacher.teacher_dashboard'))
        else:
            flash('Invalid email or password', 'error')
    
    return render_template('teacher_login.html')

@teacher_bp.route('/teacher/dashboard')
@login_required('teacher')
def teacher_dashboard():
    student_count = Student.query.count()
    book_count = Book.query.count()
    today = datetime.now().date()
    login_count = StudentActivity.query.filter_by(date=today).count()
    feedback_count = Feedback.query.count()
    
    return render_template('teacher_dashboard.html',
                         student_count=student_count,
                         book_count=book_count,
                         login_count=login_count,
                         feedback_count=feedback_count)

@teacher_bp.route('/teacher/add_student', methods=['GET', 'POST'])
@login_required('teacher')
def add_student():
    if request.method == 'POST':
        user_id = request.form.get('user_id')
        email = request.form.get('email')
        password = request.form.get('password')
        
        if Student.query.filter_by(user_id=user_id).first():
            flash('User ID already exists', 'error')
        elif Student.query.filter_by(email=email).first():
            flash('Email already exists', 'error')
        else:
            barcode_path = generate_barcode(user_id)
            
            student = Student(
                user_id=user_id,
                email=email,
                password=generate_password_hash(password, method='pbkdf2:sha256'),
                barcode_path=os.path.basename(barcode_path)
            )
            db.session.add(student)
            db.session.commit()
            
            subject = "Library System Login Credentials"
            body = f"""Welcome to College Library System!

Your login credentials:
User ID: {user_id}
Password: {password}

Please scan your barcode during login and logout.
The barcode is attached to this email.

Library Timings: 9:00 AM to 5:00 PM
"""
            
            if send_email(email, subject, body, barcode_path):
                flash('Student added successfully! Email sent with barcode.', 'success')
            else:
                flash('Student added but email failed to send.', 'warning')
            
            return redirect(url_for('teacher.add_student'))
    
    return render_template('add_student.html')

@teacher_bp.route('/teacher/add_book', methods=['GET', 'POST'])
@login_required('teacher')
def add_book():
    if request.method == 'POST':
        if 'book' in request.files:
            file = request.files['book']
            if file.filename != '':
                filename = secure_filename(file.filename)
                filepath = os.path.join(current_app.config['BOOK_FOLDER'], filename)
                file.save(filepath)
                
                book = Book(
                    title=request.form.get('title', filename),
                    filename=filename
                )
                db.session.add(book)
                db.session.commit()
                flash('Book uploaded successfully!', 'success')
    
    books = Book.query.all()
    return render_template('add_book.html', books=books)

@teacher_bp.route('/teacher/delete_book/<int:book_id>')
@login_required('teacher')
def delete_book(book_id):
    book = Book.query.get(book_id)
    if book:
        filepath = os.path.join(current_app.config['BOOK_FOLDER'], book.filename)
        if os.path.exists(filepath):
            os.remove(filepath)
        
        db.session.delete(book)
        db.session.commit()
        flash('Book deleted successfully!', 'success')
    
    return redirect(url_for('teacher.add_book'))

@teacher_bp.route('/teacher/view_activity')
@login_required('teacher')
def view_activity():
    today = datetime.now().date()
    activities = StudentActivity.query.filter_by(date=today).all()
    
    activity_data = []
    for activity in activities:
        student = Student.query.get(activity.student_id)
        if student:
            activity_data.append({
                'student': student,
                'activity': activity
            })
    
    return render_template('view_activity.html', activities=activity_data, today=today)

@teacher_bp.route('/teacher/view_feedback')
@login_required('teacher')
def view_feedback():
    feedbacks = Feedback.query.order_by(Feedback.submitted_at.desc()).all()
    
    feedback_data = []
    for feedback in feedbacks:
        student = Student.query.get(feedback.student_id)
        feedback_data.append({
            'feedback': feedback,
            'student': student
        })
    
    return render_template('view_feedback.html', feedbacks=feedback_data)

@teacher_bp.route('/teacher/stars', methods=['GET', 'POST'])
@login_required('teacher')
def manage_stars():
    if request.method == 'POST':
        student_id = request.form.get('student_id')
        stars = request.form.get('stars')
        
        student = Student.query.get(student_id)
        if student:
            student.stars = int(stars)
            db.session.commit()
            flash(f'Updated stars for {student.user_id}', 'success')
    
    students = Student.query.all()
    return render_template('stars.html', students=students)

@teacher_bp.route('/teacher/logout')
def teacher_logout():
    session.clear()
    return redirect(url_for('teacher.teacher_login'))