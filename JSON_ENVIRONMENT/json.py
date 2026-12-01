import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")
headers = {"X-API-KEY": API_KEY}

# 1. Send API Key in headers
try:
    response = requests.get(
        "https://httpbin.org",
        headers=headers,
        timeout=5
    )
    response.raise_for_status()
    data = response.json()
    received_key = data.get("headers", {}).get("X-Api-Key")
    print("Server received key:", received_key)
except requests.exceptions.Timeout:
    print("Request timeout: please try again")
except requests.exceptions.ConnectionError:
    print("Connection error: please check your internet")

# 2. Handle request timeout
try:
    response = requests.get("https://httpbin.org/delay/10", timeout=3)
    response.raise_for_status()
except requests.exceptions.Timeout:
    print("Timeout after 3 seconds: please try again")
except requests.exceptions.ConnectionError:
    print("Connection error: please check your internet")

# 3. Handle HTTP 500 server error
try:
    response = requests.get("https://httpbin.org/status/500", timeout=5)
    response.raise_for_status()
except requests.exceptions.HTTPError:
    print("Server error 500 handled")
except requests.exceptions.Timeout:
    print("Request timeout: please try again")
except requests.exceptions.ConnectionError:
    print("Connection error: please check your internet")

# 4. Fetch JSON and save specific fields
try:
    response = requests.get("https://httpbin.org/json", timeout=5)
    response.raise_for_status()
    json_data = response.json()

    title = json_data.get("slideshow", {}).get("title")
    author = json_data.get("slideshow", {}).get("author")

    result = {
        "title": title,
        "author": author
    }

    with open("result.json", "w") as file:
        json.dump(result, file, indent=2)
    print("JSON data saved successfully")

except requests.exceptions.Timeout:
    print("Request timeout: please try again")
except requests.exceptions.ConnectionError:
    print("Connection error: please check your internet")
except requests.exceptions.HTTPError:
    print("HTTP error occurred")


 