import flet as ft
import requests
import os
from dotenv import load_dotenv

load_dotenv()

# main page of app
def main(page: ft.Page):
    page.title = 'Weather App'
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 20
    page.window_width = 500
    page.window_height = 600

   
    # weather api
    weather_api_key = os.getenv('WEATHER_API')
    
    def btn_click_handler(e: ft.Event[ft.Button]):
        city = city_input.value
        # Try except block in high level fn
        print(city)
        try:
            get_weather(city)
            page.update()
        except KeyError as err:
            weather_response_text.color = 'red'
            weather_response_text.value = f'An error occurred: {err}'
            page.update()
        except NameError as err:
            weather_response_text.color = 'red'
            weather_response_text.value = f'{err}'
            page.update()

    def get_weather(city_input):
        # Obtain response from API
        response = requests.get(f'https://api.openweathermap.org/data/2.5/weather?q={city_input}&appid={weather_api_key}')
        weather_data = response.json()

        # Error Handling (low level function)
        if city_input == '':
            raise KeyError('City cannot be empty')
        if weather_data['cod'] == '404':
            raise NameError(f'An error occurred, {weather_data['message']}')

        current_weather_value = weather_data['weather'][0]['description']
        current_city_value = weather_data['name']
        print(current_weather_value, current_city_value)

        # Display the weather in widget
        weather_response_text.color = 'green'
        weather_response_text.value = f'City name: {current_city_value}, Current weather: {current_weather_value}'
        page.update()

    # define input widgets
    weather_response_text = ft.Text('')
    title_label = ft.Text('Simple Weather App', size=24, weight=ft.FontWeight.BOLD)
    city_input = ft.TextField(label='Enter City', width=300)
    get_weather_button = ft.Button(content="Get the Weather", on_click=btn_click_handler )
   
    
  
    
    # adding elements to canvas
    page.add(title_label, city_input, weather_response_text, get_weather_button)
ft.run(main)