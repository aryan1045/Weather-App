import requests

API_KEY = "ddfa48d86fc44b9e87d61529262903 "

def get_weather(city):
    try:
        url = f"http://api.weatherapi.com/v1/current.json?key={API_KEY}&q={city}"
        response = requests.get(url)

        if response.status_code != 200:
            print(" Error fetching data")
            return

        data = response.json()

        # Parse JSON
        location = data["location"]["name"]
        country = data["location"]["country"]
        temp = data["current"]["temp_c"]
        humidity = data["current"]["humidity"]
        condition = data["current"]["condition"]["text"]

        print("\n Weather Report")
        print(f"Location: {location}, {country}")
        print(f"Temperature: {temp}°C")
        print(f"Humidity: {humidity}%")
        print(f"Condition: {condition}")

    except Exception as e:
        print("Error:", e)


def main():
    print("Weather App ")
    
    while True:
        city = input("\nEnter city name (or 'exit'): ")
        if city.lower() == "exit":
            break

        get_weather(city)


if __name__ == "__main__":
    main()
