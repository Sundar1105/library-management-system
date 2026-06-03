import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.image import MIMEImage
from flask import current_app

def send_email(to_email, subject, body, barcode_path=None):
    """Send email with optional barcode attachment"""
    try:
        sender_email = current_app.config['MAIL_SENDER']
        sender_password = current_app.config['MAIL_PASSWORD']
        
        msg = MIMEMultipart()
        msg['From'] = sender_email
        msg['To'] = to_email
        msg['Subject'] = subject
        
        msg.attach(MIMEText(body, 'plain'))
        
        # Attach barcode if provided
        if barcode_path and os.path.exists(barcode_path):
            with open(barcode_path, 'rb') as f:
                img = MIMEImage(f.read())
                img.add_header(
                    'Content-Disposition',
                    'attachment',
                    filename=os.path.basename(barcode_path)
                )
                msg.attach(img)
        
        # Send email
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(sender_email, sender_password)
        server.sendmail(sender_email, to_email, msg.as_string())
        server.quit()
        
        return True
    except Exception as e:
        print(f"Email error: {e}")
        return False