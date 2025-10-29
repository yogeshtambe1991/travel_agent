"""
Weather Tool for CrewAI agents
Integrates with WeatherAPI.com to fetch weather data
"""

import os
import requests
from typing import Dict, Any, Optional, List
from datetime import datetime
from pydantic import Field, BaseModel
from crewai.tools import BaseTool


class WeatherToolSchema(BaseModel):
    """Input schema for Weather Tool"""
    location: str = Field(..., description="Location name (e.g., 'Goa, India')")
    start_date: Optional[str] = Field(None, description="Optional start date in YYYY-MM-DD format")
    end_date: Optional[str] = Field(None, description="Optional end date in YYYY-MM-DD format")


class WeatherTool(BaseTool):
    name: str = "Weather API Tool"
    description: str = (
        "Fetches weather data for a specific location and date range. "
        "Provides current weather, forecasts, and historical data. "
        "Input should be a location name (e.g., 'Goa, India') and optional date range. "
        "Returns temperature, rainfall, humidity, conditions, and travel recommendations."
    )
    args_schema: type[BaseModel] = WeatherToolSchema

    # ✅ Declare environment variables and constants as Pydantic fields
    api_key: Optional[str] = Field(default_factory=lambda: os.getenv("WEATHER_API_KEY"))
    base_url: str = "http://api.weatherapi.com/v1"

    # 👇 CrewAI tools now implement `_run` as the entry point
    def _run(
        self, location: str, start_date: Optional[str] = None, end_date: Optional[str] = None
    ) -> str:
        if not self.api_key:
            return "❌ WEATHER_API_KEY not found in environment variables."

        try:
            current_weather = self._get_current_weather(location)
            forecast_data = (
                self._get_forecast(location, start_date, end_date) if start_date else None
            )
            return self._format_weather_data(current_weather, forecast_data, location)
        except Exception as e:
            return f"Error fetching weather data: {str(e)}"

    # --- Helper methods ---

    def _get_current_weather(self, location: str) -> Dict[str, Any]:
        url = f"{self.base_url}/current.json"
        params = {"key": self.api_key, "q": location, "aqi": "no"}
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()

    def _get_forecast(
        self, location: str, start_date: str, end_date: Optional[str] = None
    ) -> Dict[str, Any]:
        url = f"{self.base_url}/forecast.json"
        if end_date:
            start = datetime.strptime(start_date, "%Y-%m-%d")
            end = datetime.strptime(end_date, "%Y-%m-%d")
            days = min((end - start).days + 1, 14)
        else:
            days = 7

        params = {"key": self.api_key, "q": location, "days": days, "aqi": "no", "alerts": "no"}
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()

    def _format_weather_data(
        self, current: Dict[str, Any], forecast: Optional[Dict[str, Any]], location: str
    ) -> str:
        result: List[str] = []

        # Current weather
        if current:
            loc = current.get("location", {})
            curr = current.get("current", {})
            result.append(f"=== Current Weather for {loc.get('name', location)} ===")
            result.append(f"Local Time: {loc.get('localtime', 'N/A')}")
            result.append(f"Temperature: {curr.get('temp_c', 'N/A')}°C")
            result.append(f"Condition: {curr.get('condition', {}).get('text', 'N/A')}")
            result.append(f"Humidity: {curr.get('humidity', 'N/A')}%")
            result.append(f"Wind: {curr.get('wind_kph', 'N/A')} km/h")
            result.append("")

        # Forecast
        if forecast and "forecast" in forecast:
            result.append("=== Weather Forecast ===")
            for day in forecast["forecast"]["forecastday"][:7]:
                date = day.get("date", "N/A")
                day_data = day.get("day", {})
                result.append(f"\n📅 {date}:")
                result.append(f"  Max: {day_data.get('maxtemp_c', 'N/A')}°C, "
                              f"Min: {day_data.get('mintemp_c', 'N/A')}°C")
                result.append(f"  Condition: {day_data.get('condition', {}).get('text', 'N/A')}")
                result.append(f"  Chance of Rain: {day_data.get('daily_chance_of_rain', 'N/A')}%")
            result.append("")

        # Recommendations
        result.append("=== Travel Recommendations ===")
        recommendations = self._generate_recommendations(current, forecast)
        result.extend(recommendations)

        return "\n".join(result)

    def _generate_recommendations(
        self, current: Dict[str, Any], forecast: Optional[Dict[str, Any]]
    ) -> List[str]:
        recommendations = []
        curr = current.get("current", {})
        temp = curr.get("temp_c", 25)
        precip = curr.get("precip_mm", 0)

        if temp < 15:
            recommendations.append("❄️ Cool weather - Pack warm clothes")
        elif temp > 35:
            recommendations.append("🌡️ Very hot - Stay hydrated, plan indoor activities midday")
        else:
            recommendations.append("✅ Pleasant temperature for outdoor activities")

        if precip > 5 or (forecast and self._check_rain_forecast(forecast)):
            recommendations.append("🌧️ Rain expected - Consider indoor attractions")
        else:
            recommendations.append("☀️ Great weather for outdoor sightseeing")

        return recommendations

    def _check_rain_forecast(self, forecast: Dict[str, Any]) -> bool:
        for day in forecast.get("forecast", {}).get("forecastday", []):
            if day.get("day", {}).get("daily_chance_of_rain", 0) > 60:
                return True
        return False


# Simple wrapper function
def get_weather_info(location: str, date: Optional[str] = None) -> str:
    tool = WeatherTool()
    return tool._run(location, date)
