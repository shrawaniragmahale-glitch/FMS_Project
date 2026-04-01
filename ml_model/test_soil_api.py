import requests

url = "http://127.0.0.1:5000/predict_soil"

data = {
    "N": 70,
    "P": 60,
    "K": 65,
    "ph": 6.5,
    "moisture": 45
}

response = requests.post(url, json=data)

print("Status Code:", response.status_code)
print("Response:", response.json())
