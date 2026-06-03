📚 Library Management System

A comprehensive Library Management System with barcode authentication, email integration, and activity tracking.



- **Teacher Dashboard**: Manage students, books, and view activities
- **Student Portal**: Login/Logout with barcode scanning, read books, submit feedback
- **Barcode Authentication**: Each student gets a unique barcode via email
- **Email Integration**: Automatic email with barcode attachment on student registration
- **Book Management**: Upload, view, and manage PDF books
- **Activity Tracking**: Track student login/logout time and duration
- **Feedback System**: Students can submit feedback to teachers
- **Star Rating System**: Teachers can award stars to students
- **Time-based Access**: Library accessible only before 5:00 PM

## 🛠️ Tech Stack

- **Backend**: Flask (Python)
- **Database**: SQLite with SQLAlchemy ORM
- **Barcode**: python-barcode, pyzbar, OpenCV
- **Email**: SMTP (Gmail)
- **Frontend**: HTML, CSS, JavaScript

## 📋 Prerequisites

- Python 3.8 or higher
- Gmail account (for sending emails)
- Git (optional)

## 🚀 Installation Guide

### Step 1: Clone or Download the Project

```bash
git clone https://github.com/YOUR_USERNAME/library-management-system.git
cd library-management-system


### Step 2:Create Python Environment 
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate

### Step 3: install requirements 

pip install -r requirements.txt


Step 4: Configure Email Settings (IMPORTANT!)
⚠️ You MUST use your own Gmail account for emails to work

4.1 Enable 2-Factor Authentication on your Gmail
Go to Google Account

Click on Security in left sidebar

Under "Signing in to Google", click 2-Step Verification

Follow the steps to enable it

4.2 Generate App Password
After enabling 2FA, go back to Security page

Search for "App passwords" (or find under "How you sign in to Google")

Select:

App: Mail

Device: Other (Custom name)

Name: Library System

Click Generate

Copy the 16-digit password (it looks like: xxxx xxxx xxxx xxxx)

4.3 Update config.py with YOUR credentials
Open config.py and replace these lines:

# Before (placeholders):
MAIL_SENDER = "your_email@gmail.com"
MAIL_PASSWORD = "your_app_password"

# After (your actual credentials):
MAIL_SENDER = "your_real_email@gmail.com"      # 👈 YOUR email
MAIL_PASSWORD = "abcd efgh ijkl mnop"          # 👈 YOUR 16-digit app password


Step 5: Run the Application
python run.py


Step 6: Access the Application
Open your browser and go to: http://127.0.0.1:5000

Default Teacher Login:

Email: teacher@gmail.com

Password: 123