from app import create_app, db
from app.models import Teacher, Student, Book, StudentActivity, Feedback
from werkzeug.security import generate_password_hash

app = create_app()

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        
        # Create default teacher account if not exists
        if not Teacher.query.filter_by(email='teacher@gmail.com').first():
            teacher = Teacher(
                email='teacher@gmail.com',
                password=generate_password_hash('123', method='pbkdf2:sha256')
            )
            db.session.add(teacher)
            db.session.commit()
            print("Default teacher account created: teacher@gmail.com / 123")
    
    app.run(
        debug=app.config['DEBUG'],
        host=app.config['HOST'],
        port=app.config['PORT']
    )