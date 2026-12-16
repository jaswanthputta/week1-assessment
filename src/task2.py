# =====================================================
# TASK 2: File handling,environment variables and API requests
# =====================================================

import csv
import json
import os
from pathlib import Path

import requests
from dotenv import load_dotenv


# Project folder paths

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"

EMPLOYEE_FILE = DATA_DIR / "employees.csv"


# Question 1: Read employees.csv using csv.DictReader

employees = []

with open(EMPLOYEE_FILE, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        row["id"] = int(row["id"])
        row["salary"] = int(row["salary"])
        employees.append(row)

print("Rows read:", len(employees))


# Question 2: Write employee data into employees.json

with open(DATA_DIR / "employees.json", "w", encoding="utf-8") as file:
    json.dump(employees, file, indent=4)

print("employees.json created successfully")


# Question 3: Create high_earners.csv
# Keep employees whose salary is above 50000

high_earners = [
    emp for emp in employees
    if emp["salary"] > 50000
]

with open(
    DATA_DIR / "high_earners.csv",
    "w",
    newline="",
    encoding="utf-8"
) as file:

    fieldnames = ["id", "name", "department", "salary", "city"]

    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(high_earners)

print("High earners:", len(high_earners))


# Question 4: Load API key from .env file

load_dotenv(BASE_DIR / ".env")

api_key = os.getenv("API_KEY")

# JSONPlaceholder does not require an API key.
# Do not print or expose secret API keys.


# Question 5: Send GET request with timeout=5

api_url = "https://jsonplaceholder.typicode.com/users"

try:
    response = requests.get(api_url, timeout=5)
    response.raise_for_status()

    users = response.json()

    # Print id, name and email of first three users

    for user in users[:3]:
        print(
            user.get("id"),
            "-",
            user.get("name"),
            "-",
            user.get("email")
        )

    # Question 6: Parse nested JSON using .get()

    for user in users:
        address = user.get("address", {})
        city = address.get("city", "Unknown")

        user["city"] = city

    # Question 7: Save API response into users.json

    with open(
        DATA_DIR / "users.json",
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(users, file, indent=4)

    print("users.json created successfully")


except requests.exceptions.Timeout:
    print("Error: Request timed out")

except requests.exceptions.ConnectionError:
    print("Error: Connection problem")

except requests.exceptions.HTTPError as error:
    print("HTTP Error:", error)

except requests.exceptions.RequestException as error:
    print("Request Error:", error)


# Question 8: Handle 404 error for /users/9999

try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users/9999",
        timeout=5
    )

    if response.status_code == 404:
        print("/users/9999 -> 404 Not found")
    else:
        response.raise_for_status()
        print(response.json())

except requests.exceptions.Timeout:
    print("404 request timed out")

except requests.exceptions.ConnectionError:
    print("404 connection problem")

except requests.exceptions.RequestException as error:
    print("404 request error:", error)
