import requests
import json

def test_registration():
    # Testing with the machine's IP instead of localhost
    url = "http://10.20.123.96:5000/register"
    payload = {
        "username": "test_ping",
        "email": "ping@test.com",
        "password": "password123"
    }
    headers = {'Content-Type': 'application/json'}

    print(f"Attempting to connect to: {url}")
    try:
        response = requests.post(url, data=json.dumps(payload), headers=headers, timeout=5)
        print(f"Status Code: {response.status_code}")
        print(f"Response Body: {response.text}")
    except Exception as e:
        print(f"Error connecting to {url}: {e}")

if __name__ == "__main__":
    test_registration()
