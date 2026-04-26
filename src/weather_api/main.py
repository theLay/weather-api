from fastapi import FastAPI, HTTPException, Query
import httpx

app = FastAPI(title="Weather API")

CITIES: dict[str, dict[str, float]] = {
    "seoul":   {"latitude": 37.5665, "longitude": 126.9780},
    "busan":   {"latitude": 35.1796, "longitude": 129.0756},
    "jeju":    {"latitude": 33.4996, "longitude": 126.5312},
    "tokyo":   {"latitude": 35.6762, "longitude": 139.6503},
    "newyork": {"latitude": 40.7128, "longitude": -74.0060},
}

OPEN_METEO_URL = "https://api.open-meteo.com/v1/forecast"


@app.get("/weather")
async def get_weather(city: str = Query(default="seoul", description="City name")):
    coords = CITIES.get(city.lower())
    if coords is None:
        raise HTTPException(
            status_code=404,
            detail=f"Unknown city '{city}'. Available: {', '.join(CITIES)}",
        )

    params = {
        **coords,
        "current": "temperature_2m,weathercode,windspeed_10m",
        "timezone": "Asia/Seoul",
    }

    async with httpx.AsyncClient() as client:
        response = await client.get(OPEN_METEO_URL, params=params)
        response.raise_for_status()

    current = response.json()["current"]
    return {
        "city": city.lower(),
        "time": current["time"],
        "temperature_c": current["temperature_2m"],
        "windspeed_kmh": current["windspeed_10m"],
        "weathercode": current["weathercode"],
    }


@app.get("/cities")
async def list_cities():
    return {"cities": list(CITIES.keys())}
