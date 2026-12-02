import csv
import json
import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")
print("API key loaded:", "yes" if API_KEY else "No")

employees = []
with open(r"C:\Users\Dell\Documents\training\pythonmodules\employee.csv", "r", newline="", encoding="utf-8") as file:



    reader = csv.DictReader(file)
    for row in reader:
        row["id"] = int(row["id"])
        row["salary"] = int(row["salary"])
        employees.append(row)

with open("employees.json", "w", encoding="utf-8") as file:
    json.dump(employees, file, indent=4)

high_earners = [emp for emp in employees if emp["salary"] > 50000]

with open("high_earners.csv", "w", newline="", encoding="utf-8") as file:
    fieldnames = ["id", "name", "department", "salary"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(high_earners)

print(f"Rows read: {len(employees)} | High earners: {len(high_earners)}")

url = "https://jsonplaceholder.typicode.com/users"
try:
    response = requests.get(url, timeout=5)
    response.raise_for_status()
    users = response.json()
    
    for user in users[:3]:
        print(f'{user.get("id")} - {user.get("name")} - {user.get("email")}')
        
    user_details = []
    for user in users:
        address = user.get("address", {})
        geo = address.get("geo", {})
        company = user.get("company", {})
        
        user_data = {
            "id": user.get("id"),
            "name": user.get("name"),
            "email": user.get("email"),
            "city": address.get("city"),
            "latitude": geo.get("lat"),
            "longitude": geo.get("lng"),
            "company_name": company.get("name")
        }
        user_details.append(user_data)
        
    with open("users.json", "w", encoding="utf-8") as file:
        json.dump(user_details, file, indent=4)
        
    print("User data saved successfully to users.json")
    
except requests.exceptions.Timeout:
    print("Error: Request timed out")
except requests.exceptions.ConnectionError:
    print("Error: Connection failed")
except requests.exceptions.HTTPError as e:
    print("HTTP Error:", e)

try:
    error_url = "https://jsonplaceholder.typicode.com/users/9999"
    error_response = requests.get(error_url, timeout=5)
    
    if error_response.status_code == 404:
        print("/users/9999 -> 404 Not found")
    else:
        error_response.raise_for_status()
        print("Unexpected response:", error_response.status_code)
        
except requests.exceptions.Timeout:
    print("Error: Request timed out")
except requests.exceptions.ConnectionError:
    print("Error: Connection failed")
except requests.exceptions.HTTPError as e:
    print("HTTP Error:", e)
