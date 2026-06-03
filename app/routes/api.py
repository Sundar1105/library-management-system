from flask import Blueprint, request, jsonify, session, url_for
import cv2
import numpy as np
from pyzbar.pyzbar import decode
from datetime import datetime

from app import db
from app.models import Student, StudentActivity
from app.utils import is_library_open

api_bp = Blueprint('api', __name__)

@api_bp.route('/api/scan_barcode', methods=['POST'])
def api_scan_barcode():
    """API endpoint for barcode scanning"""
    mode = request.form.get('mode', 'login')
    
    if 'image' not in request.files:
        return jsonify({'success': False, 'message': 'No image provided'})
    
    file = request.files['image']
    img_array = np.frombuffer(file.read(), np.uint8)
    img = cv2.imdecode(img_array, cv2.IMREAD_GRAYSCALE)
    
    decoded_objects = decode(img)
    
    if decoded_objects:
        barcode_data = decoded_objects[0].data.decode('utf-8')
        
        if mode == 'login':
            temp_user_id = session.get('temp_user_id')
            if barcode_data == temp_user_id:
                student = Student.query.filter_by(user_id=barcode_data).first()
                if student:
                    login_time = datetime.now()
                    activity = StudentActivity(
                        student_id=student.id,
                        login_time=login_time,
                        date=login_time.date()
                    )
                    db.session.add(activity)
                    db.session.commit()
                    
                    session['user_id'] = student.id
                    session['role'] = 'student'
                    session['user_id_str'] = student.user_id
                    session['activity_id'] = activity.id
                    
                    return jsonify({
                        'success': True,
                        'message': 'Login successful!',
                        'redirect': url_for('student.student_dashboard')
                    })
        
        elif mode == 'logout':
            current_user_id = session.get('user_id_str')
            if barcode_data == current_user_id:
                activity_id = session.get('activity_id')
                activity = StudentActivity.query.get(activity_id)
                
                if activity:
                    logout_time = datetime.now()
                    activity.logout_time = logout_time
                    duration = (logout_time - activity.login_time).total_seconds() / 60
                    activity.duration_minutes = int(duration)
                    db.session.commit()
                    session.clear()
                    
                    return jsonify({
                        'success': True,
                        'message': 'Logout successful!',
                        'redirect': url_for('student.student_login')
                    })
    
    return jsonify({'success': False, 'message': 'Barcode scan failed or not matched'})