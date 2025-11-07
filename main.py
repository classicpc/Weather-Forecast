import streamlit as st
import plotly.express as px
from backend import get_data, get_current_weather
from datetime import datetime

# Add title, text input, slider, select box, and sub header
st.title("🌤️ Weather Forecast")
place = st.text_input("Place: ")
days = st.slider("Forecast Days", min_value=1, max_value=5,
                 help="Select the number of forecast days")
option = st.selectbox("Select data to view",
                      ("Temperature", "Sky"))
st.subheader(f"{option} for the next {days} days in {place}")

if place:
    # Get the temperature/sky data
    try:
        # Display current weather info with icons
        current_weather = get_current_weather(place)
        
        # Weather condition emoji mapping
        weather_emojis = {
            "Clear": "☀️",
            "Clouds": "☁️",
            "Rain": "🌧️",
            "Snow": "❄️",
            "Drizzle": "🌦️",
            "Thunderstorm": "⛈️",
            "Mist": "🌫️",
            "Smoke": "💨",      # updated to a proper smoke emoji
            "Haze": "🌁",       # updated to proper haze/fog emoji
            "Fog": "🌫️"        # fog stays as fog emoji
        }

        
        # Display current weather card
        st.markdown("---")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            current_temp = current_weather["main"]["temp"]
            feels_like = current_weather["main"]["feels_like"]
            condition = current_weather["weather"][0]["main"]
            emoji = weather_emojis.get(condition, "🌡️")
            st.metric(
                label=f"{emoji} Current Weather",
                value=f"{current_temp:.1f}°C",
                delta=f"Feels like {feels_like:.1f}°C"
            )
        
        with col2:
            # Sunrise time
            sunrise_timestamp = current_weather["sys"]["sunrise"]
            sunrise_time = datetime.fromtimestamp(sunrise_timestamp).strftime("%H:%M")
            st.metric(
                label="🌅 Sunrise",
                value=sunrise_time
            )
        
        with col3:
            # Sunset time
            sunset_timestamp = current_weather["sys"]["sunset"]
            sunset_time = datetime.fromtimestamp(sunset_timestamp).strftime("%H:%M")
            st.metric(
                label="🌇 Sunset",
                value=sunset_time
            )
        
        st.markdown("---")
        
        # Get forecast data
        filtered_data = get_data(place, days)

        if option == "Temperature":
            temperatures = [dict["main"]["temp"] for dict in filtered_data]
            dates = [dict["dt_txt"] for dict in filtered_data]
            # Create a temperature plot
            figure = px.line(x=dates, y=temperatures, labels={"x": "Dates", "y": "Temperature (°C)"})
            figure.update_traces(line_color='#FF6B6B', line_width=3)
            figure.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
            )
            st.plotly_chart(figure, config={'displayModeBar': False}, use_container_width=True)

        if option == "Sky":
            images = {"Clear": "images/clear.png", "Clouds": "images/cloud.png",
                      "Rain": "images/rain.png", "Snow": "images/snow.png"}
            sky_conditions = [dict["weather"][0]["main"] for dict in filtered_data]
            dates = [dict["dt_txt"] for dict in filtered_data]
            image_paths = [images[condition] for condition in sky_conditions]
            
            # Display info about number of forecasts
            st.info(f"📊 Showing {len(image_paths)} forecast intervals (8 per day)")
            
            st.image(image_paths, width=115, caption=dates)

    except KeyError:
        st.error("❌ That place does not exist. Please enter a valid city name.")
    except Exception as e:
        st.error(f"❌ An error occurred: {str(e)}")



