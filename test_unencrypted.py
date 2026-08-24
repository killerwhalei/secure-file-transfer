import requests

with open("node_a/secret.txt", "rb") as f:
    response = requests.post(
        "http://localhost:5000/upload",
        files={"file": ("secret.txt", f)},
        data={"encrypted": "false"}
    )

print("HTTP Status:", response.status_code)
print("Response:", response.text)