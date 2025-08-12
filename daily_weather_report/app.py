from flask import Flask, render_template

app = Flask(__name__)

@app.route('/weather')
def weather():
    weather_info = {
        "city": "Madurai",
        "temperature": 34,
        "condition": "Sunny",
        "icon": "sun.png"
    }
    return render_template("weather.html", weather=weather_info)

if __name__ == "__main__":
    app.run(debug=True)
