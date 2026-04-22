from flask import Flask, render_template,request
from weather import get_current_weather
from waitress import serve

app = Flask(__name__)

@app.route('/')
@app.route('/index')

def index():
    return render_template ('index.html')

@app.route('/weather')
def get_weather():
    city = request.args.get('city')

    # check for empty string
    if not bool(city.strip()):
        city = "patna"


    weather_data= get_current_weather(city)

    # City is not found by API
    if 'error' in weather_data:
        return render_template('city-not-found.html')
    
    # The bug
    if city in ["aman","boyfriend"]:
        return render_template("cute-bug.html")
    
    # The hot bug
    if city in ["ananya","Ananya","girlfriend"]:
        return render_template("hot-bug.html")
    
    return render_template (
        "weather.html",
        title=weather_data["location"]["name"],
        status=weather_data["current"]["condition"]["text"],
        temp = weather_data["current"]["temp_c"],
        feels_like = weather_data["current"]["feelslike_c"]
    )

if __name__ == "__main__":
    serve(app,host="0.0.0.0", port= 8000)
