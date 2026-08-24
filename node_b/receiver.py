from flask import Flask, request, jsonify
from cryptography.fernet import Fernet
import os

app = Flask(__name__)

KEY = "8LpqycMSeF20ZylMuHOjSw_-shupibDXNIVfhTqOIcQ="
fernet = Fernet(KEY.encode())

@app.route("/upload", methods=["POST"])
def upload():
    encrypted = request.form.get("encrypted", "false").lower() == "true"

    if not encrypted:
        print("ALERT: Unencrypted file rejected!", flush=True)
        return "File is unencrypted", 400

    if "file" not in request.files:
        return "No file provided", 400

    file = request.files["file"]
    encrypted_data = file.read()

    try:
        decrypted_data = fernet.decrypt(encrypted_data)
    except Exception:
        print("ALERT: Invalid encrypted data rejected!", flush=True)
        return "Invalid encrypted file", 400

    os.makedirs("/app/node_b/received", exist_ok=True)

    output = "/app/node_b/received/" + file.filename.replace(".enc", "")

    with open(output, "wb") as f:
        f.write(decrypted_data)

    print(f"Accepted encrypted file: {file.filename}", flush=True)
    print(f"Written to: {output}", flush=True)

    return jsonify({
        "status": "accepted",
        "message": "Encrypted file accepted"
    }), 200

@app.route("/health")
def health():
    return "node_b is running", 200

app.run(host="0.0.0.0", port=5000)
