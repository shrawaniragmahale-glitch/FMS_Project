import requests

url = "http://127.0.0.1:5000/predict_price"

data = {
    "STATE": "Maharashtra",
    "Commodity": "Onion",
    "Year": 2024,
    "Month": 6
}

response = requests.post(url, json=data)

print("Status Code:", response.status_code)
print("Response:", response.json())