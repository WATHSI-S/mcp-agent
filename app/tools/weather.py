"""Weather tool: mock weather data for ~20 major cities."""

from datetime import datetime, timezone

CITY_WEATHER: dict[str, tuple[int, int, str, int]] = {
    "beijing": (15, 55, "Partly Cloudy", 12),
    "shanghai": (22, 70, "Overcast", 8),
    "tokyo": (18, 65, "Clear", 5),
    "london": (12, 80, "Rainy", 20),
    "new york": (10, 45, "Sunny", 15),
    "paris": (14, 60, "Cloudy", 10),
    "sydney": (26, 40, "Sunny", 18),
    "dubai": (38, 15, "Sunny", 7),
    "moscow": (-2, 85, "Snowy", 25),
    "singapore": (31, 90, "Thunderstorm", 6),
    "berlin": (8, 72, "Drizzle", 14),
    "los angeles": (24, 30, "Clear", 9),
    "chicago": (6, 58, "Windy", 28),
    "toronto": (4, 50, "Cloudy", 17),
    "seoul": (16, 60, "Fair", 11),
    "mumbai": (35, 75, "Humid", 4),
    "sao paulo": (22, 82, "Rain Showers", 13),
    "cairo": (33, 20, "Sunny", 10),
    "bangkok": (33, 88, "Scattered Thunderstorms", 3),
    "istanbul": (11, 68, "Partly Cloudy", 16),
}


def get_weather(city: str, units: str = "metric") -> dict:
    key = city.strip().lower()
    data = CITY_WEATHER.get(key)

    if data is None:
        return {
            "status": "error",
            "message": (
                f"City '{city}' not found. "
                f"Available: {', '.join(sorted(CITY_WEATHER.keys()))}"
            ),
        }

    temp_c, humidity, condition, wind_kmh = data

    if units == "imperial":
        temperature = f"{round(temp_c * 9 / 5 + 32, 1)}F"
        wind = f"{round(wind_kmh * 0.621, 1)} mph"
    else:
        temperature = f"{temp_c}C"
        wind = f"{wind_kmh} km/h"

    return {
        "status": "success",
        "city": key.title(),
        "temperature": temperature,
        "humidity": f"{humidity}%",
        "condition": condition,
        "wind_speed": wind,
        "updated_at": datetime.now(timezone.utc).isoformat(),
    }
