from flask import Flask, request, jsonify
from flask_cors import CORS
from PyPDF2 import PdfReader
import os

app = Flask(__name__)
CORS(app)

UPLOAD_FOLDER = "uploads"

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

@app.route("/")
def home():
    return jsonify({"message": "ResuMatch Backend Running"})

@app.route("/upload", methods=["POST"])
def upload():

    if "resume" not in request.files:
        return jsonify({"message": "No file uploaded"}), 400

    file = request.files["resume"]

    if file.filename == "":
        return jsonify({"message": "No file selected"}), 400

    filepath = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(filepath)

    # Read PDF
    reader = PdfReader(filepath)

    resume_text = ""

    for page in reader.pages:
        text = page.extract_text()
        if text:
            resume_text += text + "\n"

    # Dummy ATS Score
    ats_score = 85

    return jsonify({
        "message": "Resume uploaded successfully!",
        "filename": file.filename,
        "resume_text": resume_text,
        "ats_score": ats_score
    })

if __name__ == "__main__":
    app.run(debug=True)