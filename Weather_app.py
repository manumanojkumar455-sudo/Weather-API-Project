import requests

API_KEY = "bd71ade2c5fb15900349c944b91c6149"

history = []

while True:

    city = input("\nEnter City Name (or exit): ")

    if city.lower() == "exit":
        print("\nSearch History:")
        for h in history:
            print("-", h)
        break

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    try:
        response = requests.get(url)

        if response.status_code == 200:

            data = response.json()

            city_name = data["name"]
            country = data["sys"]["country"]
            temp = data["main"]["temp"]
            humidity = data["main"]["humidity"]
            weather = data["weather"][0]["description"]

            history.append(city_name)

            print("\nWeather Information")
            print("-------------------")
            print("City:", city_name)
            print("Country:", country)
            print("Temperature:", temp, "°C")
            print("Humidity:", humidity, "%")
            print("Weather:", weather)

        else:
            print("City not found or API key invalid.")

    except Exception as e:
        print("Error:", e)