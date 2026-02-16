import requests

def getWeatherInfo():
   Weather_url = "https://open-meteo.com/en/docs?latitude=35.9167&longitude=14.4333"

   try:
    response = requests.get("https://open-meteo.com/en/docs?latitude=35.9167&longitude=14.4333")
    if response.status_code == 200:
        info = response.json()

        temperature = info["hourly"]["temperature_2m"]
        max =
        mininum =
        average =
        farenheit = [(temperature * 2) + 30]
        print("On today's broadcast for Malta's weather report")
        print("The highest or max temperature: ", info["temperature"])
        print("The lowest or minimum temperature: ", info["temperature"])
        print("The average temperature: ", info["temperature"])
        print("Temperatures in farenheit: ", info["temperature"])
        
        else:
            print(response.status_code)
            return "Error: Could not retrieve information."
 
    except Exception as e:
       return f"Error: {str(e)}"

getWeatherInfo()


