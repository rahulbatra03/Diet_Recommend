import os
import requests

# Set your key
KEY = "YOUR_API_KEY_HERE" #It will print out the models available for your API key.
url = "https://generativelanguage.googleapis.com/v1beta/models?key=" + KEY

resp = requests.get(url)
data = resp.json()

print("Models available for your API key:")
for m in data.get("models", []):
    print(m.get("name"))