import requests
import streamlit as st

# Securely load API key from secrets
API_KEY = st.secrets["OPENWEATHER_API_KEY"]


@st.cache_data(ttl=600)  # Cache for 10 minutes
def get_data(place, forecast_days=None):
    """Get weather forecast data from OpenWeatherMap API."""
    url = f"https://api.openweathermap.org/data/2.5/forecast?q={place}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    data = response.json()
    filtered_data = data["list"]
    nr_values = 8 * forecast_days
    filtered_data = filtered_data[:nr_values]
    return filtered_data


@st.cache_data(ttl=600)  # Cache for 10 minutes
def get_current_weather(place):
    """Get current weather data including sunrise/sunset times."""
    url = f"https://api.openweathermap.org/data/2.5/weather?q={place}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    data = response.json()
    return data



