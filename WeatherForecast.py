import requests

def getWeatherInfo():
    url = "https://api.open-meteo.com/v1/forecast?latitude=35.9375&longitude=14.3754&hourly=temperature_2m"

    params = {
        "hourly": "temperature_2m"
    }

    try:
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()

            temperature = data["hourly"]["temperature_2m"]

            maxTemperature = max(temperature)
            minimumTemperature = min(temperature)
            averageTemperature = sum(temperature) / len(temperature)
            fahrenheit = [(temp * 9/5) + 32 for temp in temperature]
            averageFarenheit = sum(fahrenheit)/len(fahrenheit)


            print("On today's broadcast for Malta's weather report 🎤🌧️ ")
            print(f"The highest temperature: {maxTemperature}°C")
            print(f"The lowest temperature: {minimumTemperature}°C")
            print(f"The average temperature: {averageTemperature:.2f}°C")
            print(f"Avergae of the temperatures in Fahrenheit: {averageFarenheit:.2f}°F")

        else:
            print(response.status_code)
            return "Error: Could not retrieve information."

    except Exception as e:
        return f"Error: {str(e)}"

getWeatherInfo()



