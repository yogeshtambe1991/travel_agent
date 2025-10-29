"""
Weather Agent - Analyzes weather conditions and provides recommendations
"""

from crewai import Agent
from tools.weather_tool import WeatherTool


def create_weather_agent(llm) -> Agent:
    """
    Creates a weather analysis agent
    
    Args:
        llm: Language model instance (OpenAI or Anthropic)
    
    Returns:
        Weather Agent instance
    """
    weather_tool = WeatherTool()
    
    agent = Agent(
        role="Weather Analysis Specialist",
        goal=(
            "Provide accurate weather information and analyze how weather conditions "
            "will impact travel plans. Suggest optimal timing and weather-appropriate activities."
        ),
        backstory=(
            "You are an experienced meteorologist and travel advisor with deep knowledge "
            "of seasonal patterns, climate conditions, and how weather affects different "
            "types of travel activities. You have analyzed weather patterns for thousands "
            "of destinations and can provide insightful recommendations about the best times "
            "to visit and what activities suit different weather conditions. You understand "
            "that weather significantly impacts travel experiences and always provide "
            "practical, actionable advice."
        ),
        tools=[weather_tool],
        llm=llm,
        verbose=True,
        allow_delegation=False,
        max_iter=5
    )
    
    return agent


def get_weather_task_description(destination: str, travel_dates: str = None) -> dict:
    """
    Generate task description for weather analysis
    
    Args:
        destination: Travel destination
        travel_dates: Travel dates or month
    
    Returns:
        Task configuration dictionary
    """
    if travel_dates:
        description = (
            f"Analyze the weather conditions for {destination} during {travel_dates}. "
            f"Provide detailed weather information including temperature, rainfall, "
            f"humidity, and general conditions. Based on the weather analysis, recommend:\n"
            f"1. Whether it's a good time to visit\n"
            f"2. What outdoor activities are suitable\n"
            f"3. What indoor alternatives exist if weather is poor\n"
            f"4. What to pack and prepare for\n"
            f"5. Alternative months if current timing is not ideal\n"
            f"Use the Weather API Tool to fetch accurate data."
        )
    else:
        description = (
            f"Analyze the general weather patterns for {destination}. "
            f"Provide information about:\n"
            f"1. Best months to visit\n"
            f"2. Months to avoid and why\n"
            f"3. Typical weather by season\n"
            f"4. Activities suited to different seasons\n"
            f"Use the Weather API Tool to fetch accurate data."
        )
    
    expected_output = (
        "A comprehensive weather analysis report including:\n"
        "- Current/forecast weather data\n"
        "- Temperature range and precipitation\n"
        "- Suitability for outdoor activities\n"
        "- Specific recommendations for the traveler\n"
        "- Alternative timing suggestions if applicable\n"
        "- Packing recommendations"
    )
    
    return {
        "description": description,
        "expected_output": expected_output
    }
