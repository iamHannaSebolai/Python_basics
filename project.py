from fastapi import FastAPI
import requests

app = FastAPI()

API_KEY = "53aa57de9a40b26529324b01905972c7"

@app.get("/weather/{city}")
def get_weather(city: str):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        return {
            "city": city,
            "description": data["weather"][0]["description"],
            "temp": data["main"]["temp"]
        }
    else:
        return {"error": "City not found"}
