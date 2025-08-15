# app.py (Flask Backend)
from flask import Flask, request, jsonify
from flask_cors import CORS
import hashlib
import uuid
import qrcode
import os
import io
import base64

app = Flask(__name__)
CORS(app) # Enable CORS for frontend communication

# --- In-memory "database" for demonstration ---
# In a real app, use a proper database like PostgreSQL, MySQL, MongoDB
certificates_db = {}

# --- Helper function to generate a hash of content ---
def generate_content_hash(data):
    # For actual certificate, this would be a hash of the content itself
    # e.g., hash of the PDF bytes or image pixels.
    return hashlib.sha256(data.encode('utf-8')).hexdigest()

# --- API Endpoints ---

@app.route('/api/certificates/issue', methods=['POST'])
def issue_certificate():
    data = request.json
    if not data:
        return jsonify({"error": "No data provided"}), 400

    cert_type = data.get('certificate_type')
    holder_name = data.get('holder_name')
    date_of_issue = data.get('date_of_issue')
    issuing_authority = data.get('issuing_authority')
    certificate_content = data.get('certificate_content') # A string representation for simplicity

    if not all([cert_type, holder_name, date_of_issue, issuing_authority, certificate_content]):
        return jsonify({"error": "Missing required fields"}), 400

    certificate_id = str(uuid.uuid4())
    unique_hash = generate_content_hash(certificate_content)

    # Generate QR Code (contains the certificate_id for verification)
    qr_data = f"http://localhost:5000/verify?id={certificate_id}" # Or your actual frontend verification URL
    qr_img = qrcode.make(qr_data)
    buf = io.BytesIO()
    qr_img.save(buf, format="PNG")
    qr_base64 = base64.b64encode(buf.getvalue()).decode('utf-8')

    certificates_db[certificate_id] = {
        "certificate_id": certificate_id,
        "certificate_type": cert_type,
        "holder_name": holder_name,
        "date_of_issue": date_of_issue,
        "issuing_authority": issuing_authority,
        "unique_hash": unique_hash,
        "status": "Valid",
        "qr_code_data": qr_data
    }

    return jsonify({
        "message": "Certificate issued successfully",
        "certificate": certificates_db[certificate_id],
        "qr_code_image_base64": qr_base64
    }), 201

@app.route('/api/certificates/verify', methods=['GET'])
def verify_certificate():
    certificate_id = request.args.get('id')
    provided_hash = request.args.get('hash') # Optional: if uploading certificate content

    if not certificate_id:
        return jsonify({"error": "Certificate ID is required for verification"}), 400

    certificate = certificates_db.get(certificate_id)

    if not certificate:
        return jsonify({
            "status": "Invalid",
            "message": "Certificate not found. It might be fake, revoked, or incorrectly entered."
        }), 404

    # --- Hash comparison for integrity check (if a hash is provided by the frontend) ---
    # In a real system, if a user uploads a scanned certificate, you'd OCR it,
    # generate its hash, and compare it with the stored hash to detect tampering.
    if provided_hash and provided_hash != certificate['unique_hash']:
        return jsonify({
            "status": "Tampered",
            "message": "Certificate content has been tampered with or does not match official record.",
            "certificate_details": certificate
        }), 400


    return jsonify({
        "status": "Valid",
        "message": "Certificate is valid and registered.",
        "certificate_details": certificate
    }), 200

if __name__ == '__main__':
    app.run(debug=True) # Turn off debug in production!