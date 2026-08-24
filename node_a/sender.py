import requests
from cryptography.fernet import Fernet

NODE_B = "http://node_b:5000/upload"

KEY = "8LpqycMSeF20ZylMuHOjSw_-shupibDXNIVfhTqOIcQ="
fernet = Fernet(KEY.encode())

with open("/app/node_a/secret.txt", "rb") as f:
    original_data = f.read()

encrypted_data = fernet.encrypt(original_data)

files = {
    "file": ("secret.txt.enc", encrypted_data)
}

data = {
    "encrypted": "true"
}

response = requests.post(
    NODE_B,
    files=files,
    data=data
)

print("HTTP Status:", response.status_code)
print("Response:", response.text)
