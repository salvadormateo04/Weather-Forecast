import requests

def getWeatherInfo():
   Weather_url = "https://api.open-meteo.com/v1/forecast"

   temper = {
            "latitude": 35.9167,
            "longitude": 14.4333,
            "hourly": "temperature_2m",
            "forecast_days": 1
    }

   try:
    response = requests.get(Weather_url, params=temper)
    if response.status_code == 200:
        info = response.json()

        temperature = info["hourly"]["temperature_2m"]
        maxTemperature = max(temperature)
        mininumTemperature = min(temperature)
        averageTemperature = [(maxTemperature + mininumTemperature)/2]
        farenheit = [((temp * 9/5) + 32) for temp in temperature]

        print("On today's broadcast for Malta's weather report🎤🇲🇹")
        print(f"The highest temperature: {maxTemperature}°C")
        print(f"The lowest temperature: {mininumTemperature}°C")
        print(f"The average temperature: {averageTemperature}°C")
        print(f"Temperatures in farenheit for the yankees: {farenheit}°F")
        
    else:
        print(response.status_code)
        return "Error: Could not retrieve information."
        
   except Exception as e:
            return f"Error: {str(e)}"

getWeatherInfo()


