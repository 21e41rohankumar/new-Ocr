from flask import Flask, request, jsonify
import os
import json

app = Flask(__name__)

UPLOAD_FOLDER = "uploaded_images"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

JSON_FILE = "ocr_output2.json"

@app.route("/")
def home():
    return jsonify({"message": "API running. Use POST /upload to send image + text."})

@app.route("/upload", methods=['POST'])
def upload():
    if 'image' not in request.files:
        return jsonify({"status": "failed", "message": "No image uploaded"}), 400
    
    image = request.files['image']
    extracted_text = request.form.get('extracted_text')

    file_path = os.path.join(UPLOAD_FOLDER, image.filename)
    image.save(file_path)

    ocr_dict = {
        "image_filename": image.filename,
        "extracted_text": extracted_text if extracted_text else None
    }

    with open(JSON_FILE, 'w') as f:
        json.dump(ocr_dict, f, indent=4)

    if not extracted_text or extracted_text.strip() == "":
        return jsonify({
            "status": "failed",
            "message": "Image uploaded but no valid text received",
            "saved_image": image.filename,
            "received_data": None
        })

    return jsonify({
        "status": "success",
        "message": "Image and text received successfully",
        "saved_image": image.filename,
        "received_text": extracted_text
    })

@app.route("/data", methods=['GET'])
def get_data():
    if not os.path.exists(JSON_FILE):
        return jsonify({"error": "No OCR data found"}), 404
    
    with open(JSON_FILE, 'r') as f:
        data = json.load(f)
    
    return jsonify(data)

if __name__ == "__main__":
    app.run(host='127.0.0.1', port=5000, debug=True)
