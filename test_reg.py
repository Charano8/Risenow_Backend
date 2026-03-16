import requests
import json

def test_registration():
    url = "http://127.0.0.1:5000/register"
    payload = {
        "username": "testuser_" + str(int(1000 * 1000)), # randomish
        "email": "test@example.com",
        "password": "password123"
    }
    headers = {'Content-Type': 'application/json'}

    try:
        response = requests.post(url, data=json.dumps(payload), headers=headers)
        print(f"Status Code: {response.status_code}")
        print(f"Response Body: {response.text}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_registration()
