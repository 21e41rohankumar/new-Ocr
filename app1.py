from flask import Flask, jsonify, request
import json
import requests
import os

app = Flask(__name__)

json_file_path = r"C:\new\ocr_output1.json"
json_file_path2 = r"C:\new\ocr_output2.json"

EXTERNAL_API_URL = ""

@app.route('/')
def root():
    return jsonify({"message": "Flask OCR server is running!"})

@app.route('/data', methods=['GET'])
def get_ocr_data():
    if not os.path.exists(json_file_path):
        return jsonify({"error": "OCR JSON file not found"}), 404
    try:
        with open(json_file_path, 'r') as f:
            ocr_dict = json.load(f)
        return jsonify(ocr_dict)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/data', methods=['POST'])
def send_data_to_soft_api():
    if not os.path.exists(json_file_path):
        return jsonify({"error": "OCR JSON file not found"}), 404
    try:
        with open(json_file_path, 'r') as f:
            ocr_data = json.load(f)

        response = requests.post(EXTERNAL_API_URL, json=ocr_data)

        if response.status_code == 200:
            return jsonify({
                "message": "Data successfully sent to external API",
                "external_response": response.json()
            })
        else:
            return jsonify({
                "message": "Data sending failed",
                "status_code": response.status_code,
                "response_text": response.text
            }), response.status_code

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/data/all', methods=['GET'])
def get_all_ocr_data():
    all_data = {}

    if os.path.exists(json_file_path):
        try:
            with open(json_file_path, 'r') as f1:
                all_data['ocr_file1'] = json.load(f1)
        except Exception as e:
            all_data['ocr_file1'] = {"error": str(e)}
    else:
        all_data['ocr_file1'] = {"error": "File 1 not found"}

    if os.path.exists(json_file_path2):
        try:
            with open(json_file_path2, 'r') as f2:
                all_data['ocr_file2'] = json.load(f2)
        except Exception as e:
            all_data['ocr_file2'] = {"error": str(e)}
    else:
        all_data['ocr_file2'] = {"error": "File 2 not found"}

    return jsonify(all_data)

if __name__ == '__main__':
    app.run(port=5000)
