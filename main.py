import os
from typing import Annotated, Any
from fastapi import FastAPI, HTTPException, Query
import uvicorn
from dotenv import load_dotenv
import httpx
from httpx import Response
from utils import success_response, format_time

load_dotenv()

API_KEY: str = os.getenv("WEATHER_API_KEY", "none")

# Base url for api call
Base_URL = "https://api.openweathermap.org/data/2.5/weather"

app = FastAPI(title="Weather API", description="Fetchs weather conditions of a particular location", version="0.1.0")

@app.get("/weather")
async def get_weather(city: Annotated[str, Query(description="city to get weather for")]) -> dict[str, Any]:
    
    params: dict[str, str] = {"q": city, "appid": API_KEY, "units": "metric"}

    async with httpx.AsyncClient() as client:
        response: Response = await client.get(Base_URL, params=params)

    if response.status_code != 200:
        raise HTTPException(status_code=404, detail="City not found")

    response_data = response.json()

    sunrise: str = format_time(response_data["sys"]["sunrise"], response_data["timezone"])
    sunset: str = format_time(response_data["sys"]["sunset"], response_data["timezone"])

    data: dict[str, Any] = {"city": response_data["name"],
            "latitude": response_data["coord"]["lat"],
            "logitude": response_data["coord"]["lon"],
            "weather": response_data["weather"][0]["main"],
            "weather_description": response_data["weather"][0]["description"],
            "temperature": response_data["main"]["temp"],
            "feels_like": response_data["main"]["feels_like"],
            "pressure": response_data["main"]["pressure"],
            "humidity": response_data["main"]["humidity"],
            "wind_speed": response_data["wind"]["speed"],
            "sunrise": sunrise,
            "sunset": sunset
            }

    return success_response(message="weather report returned successfully", data=data)


if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)
