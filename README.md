# Weather Forecast Web App 🌤️

## Overview

This web app allows you to check the weather forecast for the next 5 days in any city around the world. It provides real-time information on temperature, sky conditions, sunrise/sunset times, and current weather conditions with beautiful visualizations.

## Features

- **City Selection**: Enter the name of any city worldwide to check the weather
- **Forecast Days**: Use the slider to select 1-5 days of weather forecast
- **Data Options**: Choose between temperature charts or sky condition images
- **Current Weather Display**: See current temperature with weather condition icons
- **Sunrise & Sunset Times**: Know exactly when the sun rises and sets
- **Smart Caching**: Faster loading with 10-minute cached API responses
- **Secure API Storage**: API key stored securely in secrets file

## 🆕 Latest Improvements

### 🔐 1. Secure API Key Storage
- API key moved from source code to `.streamlit/secrets.toml`
- Safer to share code on GitHub
- Follows security best practices

### ⚡ 2. Response Caching
- API responses cached for 10 minutes
- Faster page loads on repeated queries
- Reduces unnecessary API calls
- Better user experience

### 🌅 3. Sunrise & Sunset Times
- Displays sunrise and sunset times for selected city
- Shows times in 24-hour format (HH:MM)
- Useful for planning outdoor activities

### 🌤️ 4. Weather Condition Icons
- Emoji icons for different weather conditions
- Supported conditions: ☀️ Clear, ☁️ Clouds, 🌧️ Rain, ❄️ Snow, 🌦️ Drizzle, ⛈️ Thunderstorm, 🌫️ Mist/Fog
- Current temperature with "feels like" indication
- Professional three-column dashboard layout

## Prerequisites

Before using this web app, make sure you have Python installed and the following libraries:

- [streamlit](https://streamlit.io/) - Interactive web app framework
- [plotly](https://plotly.com/python/) - Interactive plotting library
- [requests](https://docs.python-requests.org/en/latest/) - HTTP library for API requests

Install all dependencies:
```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install streamlit plotly requests
```

## Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/jalfr3d/streamlit-weather-forecast.git
cd streamlit-weather-forecast
```

### 2. Create Virtual Environment
**Windows (PowerShell):**
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS/Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Get Your API Key
1. Go to [OpenWeatherMap](https://openweathermap.org/)
2. Sign up for a free account
3. Verify your email and log in
4. Go to your [API Keys Dashboard](https://home.openweathermap.org/api_keys)
5. Copy your API key

### 5. Configure API Key
Create or edit `.streamlit/secrets.toml`:
```toml
# .streamlit/secrets.toml
OPENWEATHER_API_KEY = "your_actual_api_key_here"
```

**Important:** Never commit your `secrets.toml` file to GitHub!

## How to Run

Start the web app:
```bash
streamlit run main.py
```

Or if the above doesn't work:
```bash
python -m streamlit run main.py
```

The app will open automatically in your browser at `http://localhost:8501`

## How It Works

1. **Enter a City**: Type the name of any city in the search box
2. **Select Days**: Use the slider to choose 1-5 forecast days
3. **Choose Data View**: Select "Temperature" for charts or "Sky" for weather images
4. **View Results**: 
   - See current weather with condition icon
   - Check sunrise and sunset times
   - View temperature trends or sky conditions
   - All data updates in real-time

## Configuration

### Caching
API responses are cached for 10 minutes by default. To change this, edit `backend.py`:
```python
@st.cache_data(ttl=600)  # Change 600 to desired seconds
```

### Custom Styling
Customize the app's appearance in `main.py`:
- Modify chart colors in the plotly configuration
- Adjust layout and spacing
- Add custom CSS with `st.markdown()`

## Technical Details

### API Caching
```python
@st.cache_data(ttl=600)
def get_data(place, forecast_days=None):
    # Cached for 10 minutes
    # Cache key includes: place + forecast_days
```

### Data Sources
- **Forecast Data**: OpenWeatherMap 5-day forecast API
- **Current Weather**: OpenWeatherMap current weather API
- **Update Interval**: 3-hour forecast intervals
- **Data Points**: 8 forecasts per day (3-hour intervals)

## Troubleshooting

| Issue | Solution |
|-------|----------|
| `ModuleNotFoundError` | Run `pip install streamlit plotly requests` |
| `Invalid API key` | Check `.streamlit/secrets.toml` for typos |
| `App doesn't start` | Activate virtual environment first |
| `Port already in use` | Run `streamlit run main.py --server.port 8502` |
| Pandas circular import | Run `pip install --upgrade --force-reinstall pandas` |
| Script execution disabled | Run `python -m streamlit run main.py` instead |

## Project Structure

```
streamlit-weather-forecast/
├── .streamlit/
│   └── secrets.toml          # API key (DO NOT COMMIT)
├── .venv/                    # Virtual environment
├── images/                   # Weather condition images
│   ├── clear.png
│   ├── cloud.png
│   ├── rain.png
│   └── snow.png
├── backend.py                # API functions with caching
├── main.py                   # Main Streamlit app
├── requirements.txt          # Python dependencies
└── README.md                 # This file
```

## Notes

- Weather data updates every 3 hours from OpenWeatherMap
- Cache clears automatically after 10 minutes
- Press `C` in the app to manually clear cache
- Sunrise/sunset times are in the local timezone of the queried city
- Free API tier allows 1,000 calls per day

## Future Enhancement Ideas

- 💨 Add humidity and wind speed displays
- 📊 Show a 5-day summary card
- ⚠️ Add weather alerts/warnings
- 🌫️ Include air quality index
- 🏙️ Support for multiple cities comparison
- 🌓 Dark/light theme toggle
- 📥 Export weather data to CSV
- 📍 Geolocation support for current location

## License

This project is licensed under the MIT License. You are free to use and modify the code for your own purposes.

---

**Enjoy using the Weather Forecast Web App to stay informed about weather conditions anywhere in the world! 🌍**

