import requests

def get_uv_index(lat, lon, api_key):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&daily=uv_index_max&timezone=auto"
    try:
        response = requests.get(url)
        data = response.json()
        uv_index = data["daily"]["uv_index_max"][0]  # Today's UV index
        return uv_index
    except Exception as e:
        print("Error fetching UV index:", e)
        return None

def get_uv_suggestion(uv_index):
    if uv_index <= 2:
        return "Low risk. Safe to go outside. 😎"
    elif uv_index <= 5:
        return "Moderate risk. Use sunscreen and wear sunglasses. ☀️🕶️"
    elif uv_index <= 7:
        return "High risk. Stay in shade and wear protective clothing. ⛱️👕"
    elif uv_index <= 10:
        return "Very high risk. Avoid sun 10AM–4PM. Use SPF 30+ sunscreen. 🚫☀️"
    else:
        return "Extreme risk! Stay indoors. ⚠️🏠"

# Replace with your location
latitude = 23.0225   # e.g., Ahmedabad
longitude = 72.5714

# API key not needed for Open-Meteo
uv_index = get_uv_index(latitude, longitude, api_key=None)

if uv_index is not None:
    print(f"Today's Max UV Index: {uv_index}")
    suggestion = get_uv_suggestion(uv_index)
    print(f"Health Suggestion: {suggestion}")
else:
    print("Failed to fetch UV index.")



