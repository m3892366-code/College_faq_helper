
import os
import sys
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get Gemini API key
key = os.getenv("GEMINI_API_KEY")

# Check whether key exists
if not key:
    sys.exit(
        "No key found. Add GEMINI_API_KEY to the .env file."
    )

# Send request to Gemini
reply = requests.post(
    "https://generativelanguage.googleapis.com/v1beta/interactions",
    headers={
        "x-goog-api-key": key
    },
    json={
        "model": os.getenv(
            "GEMINI_MODEL",
            "gemini-3.5-flash-lite"
        ),
        "input": "Explain Python in simple words with three examples.",
        "store": False,
    },
    timeout=30,
)

# Print response status
print("Status:", reply.status_code)

# Check for errors
if reply.status_code != 200:
    sys.exit(reply.text)

# Print Gemini response
for step in reply.json()["steps"]:
    if step["type"] == "model_output":
        for item in step["content"]:
            if item["type"] == "text":
                print(item["text"])
