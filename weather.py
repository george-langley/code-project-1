import requests

city = input("Enter a city: ")

geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"
geo_response = requests.get(geo_url)
geo_data = geo_response.json()
if not geo_data.get("results"):
    print("City not found")
else:
    lat = geo_data["results"][0]["latitude"]
    lon = geo_data["results"][0]["longitude"]

    weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,wind_speed_10m&wind_speed_unit=mph"
    weather_response = requests.get(weather_url)
    weather_data = weather_response.json()

    temperature = weather_data["current"]["temperature_2m"]
    wind_speed = weather_data["current"]["wind_speed_10m"]
    time = weather_data["current"]["time"]

    print(f"\n{city} weather as of {time}")
    print(f"Temperature: {temperature}°C")
    print(f"Wind speed: {wind_speed}mph")
    
    #checking to see if github is working