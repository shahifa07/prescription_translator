# Start from a Python image with Ubuntu (which supports apt-get)
FROM python:3.10-slim-bullseye

# 1. Install Tesseract OCR and its English language pack
# The 'tesseract-ocr' package includes the main executable
# The 'libtesseract-dev' is often required for the Python bindings
RUN apt-get update && \
    apt-get install -y \
    tesseract-ocr \
    tesseract-ocr-eng \
    libtesseract-dev \
    libleptonica-dev \
    && rm -rf /var/lib/apt/lists/*

# 2. Set the working directory inside the container
WORKDIR /app

# 3. Copy the requirements file and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copy all other application files (your Flask app, templates, medical_dict.py)
COPY . /app

# 5. Tell the container which port to listen on (Hugging Face expects 7860 by default)
# Note: You can also use port 80 or 8080 and configure the Space README.md. 
# Sticking to the default for Python apps (7860) is usually best.
EXPOSE 7860 

# 6. Set the entry point to run the Flask app using Gunicorn
# Gunicorn is a production-ready WSGI HTTP Server.
# The command structure is: gunicorn -w [workers] -b 0.0.0.0:[port] [app_file]:[flask_app_object]
CMD exec gunicorn --bind :7860 --workers 1 app:app