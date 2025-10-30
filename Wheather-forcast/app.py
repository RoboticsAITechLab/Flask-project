from flask import Flask, render_template, request
import requests

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/get_weather', methods=['POST'])
def get_weather():
    API_KEY = "4fad22ba48bc975b9af3feb6c27ebe9f"
    # The form uses the name "location" in the template, so read that field.
    city = request.form.get('location', '').strip()
    # validate_city_name is defined below; use that name
    if not city or not validate_city_name(city):
        return render_template('index.html', error="please enter a valid city name.!")
    base_url = "http://api.openweathermap.org/data/2.5/weather?"

    params = {
        'q': city,
        'appid': API_KEY,
        'units': 'metric'  # for temperature in celsius
    }

    response = requests.get(base_url, params=params)
    # parse JSON response before accessing it
    data = response.json()

    if response.status_code == 200:
        weather = {
            "city": data["name"],
            "description": data["weather"][0]["description"],
            "temperature": data["main"]["temp"],
            "humidity": data["main"]["humidity"],
            "wind_speed": data["wind"]["speed"],
        }
        return render_template('index.html', weather=weather)

    elif response.status_code == 404:
        return render_template('index.html', error="City not found. Please enter a valid city name.")
    else:
        return render_template('index.html', error="An error occurred while fetching the weather data.")

# Function to validate the city name


def validate_city_name(city):
    return all(part.isalpha() for part in city.split()) and len(city) > 1


if __name__ == '__main__':
    app.run(debug=True)
