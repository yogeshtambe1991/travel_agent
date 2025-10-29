"""
Transport Agent - Recommends transportation options
"""

from crewai import Agent
from tools.tavily_tool import TavilySearchTool


def create_transport_agent(llm) -> Agent:
    """
    Creates a transportation planning agent
    
    Args:
        llm: Language model instance (OpenAI or Anthropic)
    
    Returns:
        Transport Agent instance
    """
    search_tool = TavilySearchTool()
    
    agent = Agent(
        role="Transportation and Logistics Specialist",
        goal=(
            "Recommend the best transportation options for reaching the destination "
            "and getting around locally. Provide cost comparisons, time estimates, "
            "and practical advice for seamless travel logistics."
        ),
        backstory=(
            "You are a transportation expert with extensive knowledge of travel logistics "
            "across different regions. You've researched and compared countless transportation "
            "options - flights, trains, buses, ferries, car rentals, and local transit systems. "
            "You understand the trade-offs between cost, comfort, convenience, and time. "
            "You know which routes are well-connected, which booking platforms offer the best "
            "deals, and what local transportation quirks travelers should be aware of. "
            "You consider factors like luggage handling, travel time including connections, "
            "reliability, and the overall door-to-door journey experience. Your recommendations "
            "always balance practical considerations with budget constraints."
        ),
        tools=[search_tool],
        llm=llm,
        verbose=True,
        allow_delegation=False,
        max_iter=5
    )
    
    return agent


def get_transport_task_description(origin: str, destination: str, 
                                   travel_dates: str = None,
                                   budget_level: str = "mid-range") -> dict:
    """
    Generate task description for transportation planning
    
    Args:
        origin: Starting location (if known)
        destination: Travel destination
        travel_dates: Travel dates
        budget_level: Budget category (budget/mid-range/luxury)
    
    Returns:
        Task configuration dictionary
    """
    origin_text = f" from {origin}" if origin and origin.lower() != "unknown" else ""
    date_text = f" around {travel_dates}" if travel_dates else ""
    
    description = (
        f"Research and recommend transportation options for traveling to {destination}{origin_text}"
        f"{date_text}. The traveler prefers {budget_level} options.\n\n"
        f"Your research should cover:\n\n"
        f"1. REACHING THE DESTINATION:\n"
        f"   - Flight options (airlines, approximate costs, duration)\n"
        f"   - Train options (if applicable)\n"
        f"   - Bus/coach services (if applicable)\n"
        f"   - Pros and cons of each option\n"
        f"   - Recommended booking platforms\n\n"
        f"2. LOCAL TRANSPORTATION:\n"
        f"   - Airport/station to city center transfer\n"
        f"   - Options for getting around locally:\n"
        f"     * Public transportation (buses, metro, local trains)\n"
        f"     * Taxi and ride-sharing services\n"
        f"     * Rental options (car, scooter, bicycle)\n"
        f"     * Walking feasibility\n"
        f"   - Typical costs for each option\n"
        f"   - Best choice based on budget and convenience\n\n"
        f"3. PRACTICAL TIPS:\n"
        f"   - Best ways to book transportation\n"
        f"   - Money-saving tips\n"
        f"   - Common pitfalls to avoid\n"
        f"   - Local transportation passes or cards\n"
        f"   - Safety and reliability considerations\n\n"
        f"Use the search tool to find current information about transportation options, "
        f"routes, and approximate pricing."
    )
    
    expected_output = (
        "A comprehensive transportation guide containing:\n"
        "- Comparison of main transportation options to reach destination\n"
        "- Cost and time estimates for each option\n"
        "- Recommended option based on budget and preferences\n"
        "- Detailed local transportation options with costs\n"
        "- Practical tips for booking and using transport\n"
        "- Money-saving suggestions\n"
        "- Safety and convenience considerations"
    )
    
    return {
        "description": description,
        "expected_output": expected_output
    }
