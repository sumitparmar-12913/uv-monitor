# uv_model.py
import requests
import os

def get_uv_index():
    api_key = os.getenv("UV_API_KEY")
    if not api_key:
        return "N/A"

    lat = 19.0760  # Mumbai latitude
    lon = 72.8777  # Mumbai longitude
    url = f"https://api.openuv.io/api/v1/uv?lat={lat}&lng={lon}"

    headers = {
        "x-access-token": api_key
    }

    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            data = response.json()
            return round(data['result']['uv'], 1)
        else:
            print("API error:", response.status_code, response.text)
            return "N/A"
    except Exception as e:
        print("Error:", e)
        return "N/A"
