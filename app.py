# app.py (Modified for Gunicorn deployment)
from flask import Flask, render_template, request, jsonify
import pytesseract
from PIL import Image
import io
import os
from medical_dict import translate_medical_text # Ensure this file is present

app = Flask(__name__)

# --- TESSERACT CONFIGURATION ---
# IMPORTANT: Since Tesseract is installed in the Docker container's
# system PATH, you must ensure this line is commented out!
# pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe' 
# --------------------------------

@app.route('/')
def index():
    """Serves the single-page HTML template."""
    return render_template('index.html')

# ... (rest of your @app.route('/translate', methods=['POST']) function)
# ...

@app.route('/translate', methods=['POST'])
def translate():
    """Handles the image upload, OCR, and medical translation."""
    if 'image' not in request.files:
        return jsonify({"error": "No image file provided"}), 400

    file = request.files['image']
    
    # Read the image file into memory
    image_stream = io.BytesIO(file.read())
    
    try:
        # Open the image using Pillow
        img = Image.open(image_stream)
        
        # 1. OCR (Handwriting Recognition)
        raw_text = pytesseract.image_to_string(img, lang='eng', config='--psm 6')
        
        if not raw_text.strip():
             return jsonify({"error": "OCR failed to extract any text. Try a clearer image."}), 400

        # 2. Medical Translation/Interpretation
        translated_text = translate_medical_text(raw_text)

        return jsonify({
            "success": True,
            "raw_ocr_text": raw_text.strip(),
            "translated_text": translated_text.strip()
        })

    except pytesseract.TesseractNotFoundError:
        # This error is less likely with the Docker approach but good to keep.
        return jsonify({"error": "Tesseract not found. Check installation in Dockerfile."}), 500
    except Exception as e:
        # Log the exception for debugging
        print(f"An error occurred: {e}") 
        return jsonify({"error": f"An unexpected error occurred: {str(e)}"}), 500

# Remove the 'if __name__ == '__main__': app.run(...)' block
# Gunicorn (from the Dockerfile) will run the app instead!