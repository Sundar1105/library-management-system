import os
import barcode
from barcode.writer import ImageWriter
from flask import current_app

def generate_barcode(user_id):
    """Generate barcode for student"""
    code128 = barcode.get_barcode_class('code128')
    barcode_obj = code128(user_id, writer=ImageWriter())
    
    filename = f"barcode_{user_id}"
    filepath = os.path.join(current_app.config['BARCODE_FOLDER'], filename)
    
    # Save barcode
    barcode_obj.save(filepath)
    
    return filepath + ".png"