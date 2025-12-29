import requests

API_KEY = "YOUR_API_KEY"  # put your real API key here

def get_weather():
    """Fetch weather from OpenWeatherMap API"""
    url = f"https://api.openweathermap.org/data/2.5/weather?q=London&appid={API_KEY}&units=metric"
    response = requests.get(url)

    if response.status_code == 200:
        weather_data = response.json()

        city = weather_data["name"]
        temp = weather_data["main"]["temp"]
        description = weather_data["weather"][0]["description"]

        return f"Weather in {city}: {temp}°C, {description}"
    else:
        return "Failed to retrieve weather."

def main():
    print("Welcome to the Weather Generator!")

    while True:
        user_input = input(
            "Press Enter to get weather, or type 'q'/'exit' to quit: "
        ).strip().lower()

        if user_input in ("q", "exit"):
            print("Goodbye!")
            break

        weather = get_weather()
        print(weather)

if __name__ == "__main__":
    main()

         

