import tkinter as tk
from tkinter import font
import requests

# apni api key add karo
# https://openweathermap.org/api se api key le sakte ho
API_KEY = ""


def get_weather():
    city = city_entry.get().strip()
    if not city:
        result_label.config(text="Please enter a city name.")
        return

    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.ConnectionError:
        result_label.config(text="Error: Internet connection check karo.")
        return
    except requests.exceptions.Timeout:
        result_label.config(text="Error: Request timed out ho gaya.")
        return
    except Exception as e:
        result_label.config(text=f"kuch galat ho gaya: {e}")
        return

    if response.status_code != 200:
        result_label.config(text=f"Error: {data.get('message', 'city not found')}")
        return

    city_name = data["name"]
    country = data["sys"]["country"]
    temperature = data["main"]["temp"]
    feels_like = data["main"]["feels_like"]
    humidity = data["main"]["humidity"]
    wind_speed = data["wind"]["speed"]
    weather_description = data["weather"][0]["description"].title()

    result_text = (
        f"{city_name}, {country}\n\n"
        f"Temperature: {temperature}°C\n"
        f"Feels Like: {feels_like}°C\n"
        f"Humidity: {humidity}%\n"
        f"Weather: {weather_description}\n"
        f"Wind Speed: {wind_speed} m/s"
    )
    result_label.config(text=result_text)


root = tk.Tk()
root.title("Weather App")
root.geometry("380x420")
root.resizable(False, False)
root.configure(bg="#ADD8E6")

title_font = font.Font(family="segoe UI", size=17, weight="bold")
label_font = font.Font(family="segoe UI", size=11)
result_font = font.Font(family="segoe UI", size=12)

title_label = tk.Label(root, text="Weather App", font=title_font, bg="#ADD8E6")
title_label.pack(pady=20)

city_entry = tk.Entry(root, font=label_font, width=25, justify="center", bg="#334155", fg="white", insertbackground="white", relief="flat")
city_entry.pack(pady=10, ipady=8)
city_entry.insert(0, "Enter city name")
city_entry.bind("<FocusIn>", lambda e: city_entry.delete(0, tk.END))
city_entry.bind("<Return>", lambda e: get_weather())

search_button = tk.Button(root, text="Get Weather", font=label_font, bg="#3b82f6", fg="white", activebackground="#2563eb", activeforeground="white", relief="flat", command=get_weather)
search_button.pack(pady=10, ipadx=10, ipady=6)

result_label = tk.Label(root, text="", font=result_font, bg="#ADD8E6", fg="#301934", justify="left", wraplength=320)
result_label.pack(pady=20)

root.mainloop()
