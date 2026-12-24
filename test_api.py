
import requests

url = "http://127.0.0.1:5000/api/reports"

report = {
    "title": "Damaged road in Biratnagar",
    "description": "There is a large pothole on the main road.",
    "category": "Roads",
    "province": "Koshi",
    "district": "Morang",
    "municipality": "Biratnagar",
    "ward": "5"
}

response = requests.post(url, json=report)

print("Status Code:", response.status_code)
print("Requested URL:", response.url)
print("Response Content:")
print(response.text)
