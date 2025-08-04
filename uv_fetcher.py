import requests

def fetch_mumbai_uv():
    try:
        url = "https://api.openuv.io/api/v1/uv?lat=19.0760&lng=72.8777"
        headers = {
            "x-access-token": "openuv-bn84rmdvhqc6x-io"  # replace with your actual key
        }
        response = requests.get(url, headers=headers)
        data = response.json()
        return data["result"]["uv"]  # This should return a float like 6.3
    except Exception as e:
        print(f"Error fetching UV: {e}")
        return "Not Available"