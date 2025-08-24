from fetch_weather import fetch_weather, parse_weather_data

def main():
    city_name = input("Enter city name: ")
    weather_data = fetch_weather(city_name)
    weather_info = parse_weather_data(weather_data)
    
    if weather_info:
        print(" Temperature (in kelvin unit) = " + str(weather_info["temperature"]) +
              "\n atmospheric pressure (in hPa unit) = " + str(weather_info["pressure"]) +
              "\n humidity (in percentage) = " + str(weather_info["humidity"]) +
              "\n description = " + str(weather_info["description"]))
    else:
        print(" City Not Found ")

if __name__ == "__main__":
    main()
