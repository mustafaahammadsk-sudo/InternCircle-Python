import requests

def get_weather(city):
    # Using wttr.in public JSON weather API (no API key required to run)
    url = f"https://wttr.in{city}?format=j1"
    try:
        response = requests.get(url)
        data = response.json()
        current = data['current_condition'][0]
        
        temp_c = current['temp_C']
        humidity = current['humidity']
        desc = current['weatherDesc'][0]['value']
        
        print(f"\n--- Live Weather in {city.title()} ---")
        print(f"Condition   : {desc}")
        print(f"Temperature : {temp_c}°C")
        print(f"Humidity    : {humidity}%")
    except Exception as e:
        print("Could not fetch weather data. Please check the city name.")

if __name__ == "__main__":
    print("=== Live Weather App ===")
    city_name = input("Enter city name (e.g., Kolkata, Delhi): ")
    get_weather(city_name)
