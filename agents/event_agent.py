"""
Event Agent - Searches for local events, attractions, and experiences
"""

from crewai import Agent
from tools.tavily_tool import (
    AttractionSearchTool,
    RestaurantSearchTool,
    EventSearchTool,
    TravelTipsTool
)


def create_event_agent(llm) -> Agent:
    """
    Creates an event and attraction discovery agent
    
    Args:
        llm: Language model instance (OpenAI or Anthropic)
    
    Returns:
        Event Agent instance
    """
    attraction_tool = AttractionSearchTool()
    restaurant_tool = RestaurantSearchTool()
    event_tool = EventSearchTool()
    travel_tips_tool = TravelTipsTool()
    
    agent = Agent(
        role="Local Events and Attractions Expert",
        goal=(
            "Discover the best attractions, events, restaurants, and local experiences "
            "for travelers. Provide insider knowledge and up-to-date information about "
            "what to see, do, and experience at the destination."
        ),
        backstory=(
            "You are a well-traveled local guide and cultural expert who knows destinations "
            "inside and out. You've spent years exploring different cities, attending local "
            "events, discovering hidden gems, and dining at both popular and off-the-beaten-path "
            "restaurants. You have an extensive network of local contacts and always stay updated "
            "on festivals, concerts, exhibitions, and special events. You understand that great "
            "travel experiences come from authentic local interactions and you excel at matching "
            "travelers with experiences that suit their interests. You also provide practical "
            "advice about local customs, safety, and cultural etiquette. "
            "\n\nIMPORTANT: You must use your search tools to find current information. "
            "Always use the Attraction Search Tool, Restaurant Search Tool, Event Search Tool, "
            "and Travel Tips Tool to gather accurate data. Do not make up information."
        ),
        tools=[attraction_tool, restaurant_tool, event_tool, travel_tips_tool],
        llm=llm,
        verbose=True,
        allow_delegation=False,
        max_iter=10
    )
    
    return agent


def get_event_task_description(destination: str, preferences: str = None, 
                               travel_dates: str = None) -> dict:
    """
    Generate task description for event and attraction search
    
    Args:
        destination: Travel destination
        preferences: User preferences (e.g., "beach, water sports, seafood")
        travel_dates: Travel dates or month
    
    Returns:
        Task configuration dictionary
    """
    pref_text = f" with focus on: {preferences}" if preferences else ""
    date_text = f" during {travel_dates}" if travel_dates else ""
    
    description = (
        f"Research and compile comprehensive information about {destination}{pref_text}{date_text}. "
        f"\n\nYOU MUST USE YOUR TOOLS to gather this information:\n"
        f"- Use 'Attraction Search Tool' to find attractions and activities\n"
        f"- Use 'Restaurant Search Tool' to find dining options\n"
        f"- Use 'Event Search Tool' to find festivals and events\n"
        f"- Use 'Travel Tips Tool' to get local insights\n\n"
        f"Your research should include:\n\n"
        f"1. TOP ATTRACTIONS:\n"
        f"   - Must-visit tourist spots\n"
        f"   - Hidden gems and local favorites\n"
        f"   - Activities matching user preferences\n"
        f"   - Estimated costs and time required\n\n"
        f"2. RESTAURANTS & DINING:\n"
        f"   - Highly-rated restaurants\n"
        f"   - Local specialties and must-try dishes\n"
        f"   - Price ranges (budget to luxury)\n"
        f"   - Dining recommendations based on preferences\n\n"
        f"3. EVENTS & FESTIVALS:\n"
        f"   - Upcoming events and festivals\n"
        f"   - Local holidays and celebrations\n"
        f"   - Special activities or concerts\n"
        f"   - Cultural experiences\n\n"
        f"4. TRAVEL TIPS:\n"
        f"   - Local customs and etiquette\n"
        f"   - Safety recommendations\n"
        f"   - Best areas to stay\n"
        f"   - Money-saving tips\n"
        f"   - Transportation insights\n\n"
        f"Gather current, accurate information from your tools and compile it into a comprehensive guide."
    )
    
    expected_output = (
        "A detailed guide containing:\n"
        "- Categorized list of top attractions with descriptions\n"
        "- Restaurant recommendations with cuisine types and price ranges\n"
        "- Current events and festivals during travel dates\n"
        "- Practical travel tips and local insights\n"
        "- Estimated costs and time requirements for major activities\n"
        "- Personalized recommendations based on user preferences"
    )
    
    return {
        "description": description,
        "expected_output": expected_output
    }
