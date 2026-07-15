# Weather App (Tkinter + OpenWeatherMap)

## Setup

1. Install dependency:
   ```
   pip install -r requirements.txt
   ```
   (`tkinter` comes built into standard Python installs. On some Linux
   distros you may need `sudo apt-get install python3-tk`.)

2. Get a free API key from https://openweathermap.org/api and paste it into
   `API_KEY` in `weather_app.py`. Better still, load it from an environment
   variable instead of hardcoding it:
   ```python
   import os
   API_KEY = os.environ.get("OPENWEATHER_API_KEY", "")
   ```
   Note: a brand-new OpenWeatherMap key can take up to a couple of hours to
   activate — if you get an "invalid API key" error right after signing up,
   just wait a bit and try again.

## Run

```
python weather_app.py
```

Type a city name and press Enter or click "Get Weather" to see temperature,
feels-like, humidity, description, and wind speed.
