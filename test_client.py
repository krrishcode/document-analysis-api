import requests
import base64
import json
import os

# Read the test document
file_path = "test.docx"
with open(file_path, "rb") as f:
    file_bytes = f.read()

# Encode to base64
base64_encoded = base64.b64encode(file_bytes).decode('utf-8')

# API Key configured in the app
api_key = "sk_track2_987654321"

headers = {
    "x-api-key": api_key,
    "Content-Type": "application/json"
}

payload = {
    "fileName": "test.docx",
    "fileType": "docx",
    "fileBase64": base64_encoded
}

print(f"Sending test.docx to http://localhost:8000/api/document-analyze...")
response = requests.post(
    "http://localhost:8000/api/document-analyze",
    headers=headers,
    data=json.dumps(payload)
)

print(f"Status Code: {response.status_code}")
try:
    print("Response JSON:")
    print(json.dumps(response.json(), indent=2))
except:
    print(response.text)
