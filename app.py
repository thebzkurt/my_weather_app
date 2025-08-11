import requests
from flask import Flask, render_template, request, jsonify, url_for, redirect, flash
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv('API_KEY')
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-change-me')

class WeatherApp(FlaskForm):
    city = StringField('City', validators=[DataRequired()])
    submit = SubmitField('Get Weather')

@app.route('/', methods=['GET', 'POST'])
def index():
    form = WeatherApp()
    if form.validate_on_submit():
        city = form.city.data
        return redirect(url_for('weather', city=city))
    return render_template('index.html', form=form)

@app.route('/weather/<city>', methods=['GET'])
def weather(city):
    try:
        url = f"{BASE_URL}?q={city}&appid={API_KEY}&units=metric"
        response = requests.get(url, timeout=10)
        data = response.json()
    except Exception:
        return render_template('weather.html', city=city, data=None, error="Hava durumu servisine ulaşılamadı.")

    if not getattr(response, 'ok', False) or not isinstance(data, dict) or 'main' not in data:
        error_message = data.get('message', 'Geçersiz yanıt') if isinstance(data, dict) else 'Geçersiz yanıt'
        return render_template('weather.html', city=city, data=None, error=error_message)

    return render_template('weather.html', city=city, data=data, error=None)

if __name__ == '__main__':
    app.run(debug=True)


