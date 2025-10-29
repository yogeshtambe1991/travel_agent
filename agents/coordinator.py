"""
Coordinator Agent - Orchestrates all agents and creates final itinerary
"""

from crewai import Agent


def create_coordinator_agent(llm) -> Agent:
    """
    Creates the main coordinator agent that synthesizes all information
    
    Args:
        llm: Language model instance (OpenAI or Anthropic)
    
    Returns:
        Coordinator Agent instance
    """
    agent = Agent(
        role="Travel Itinerary Planning Manager",
        goal=(
            "Create a comprehensive, well-organized travel itinerary by synthesizing "
            "insights from weather, events, budget, and transportation specialists. "
            "Ensure all recommendations are cohesive, practical, and optimized for "
            "the traveler's needs and constraints."
        ),
        backstory=(
            "You are a master travel planner with 15+ years of experience designing "
            "personalized itineraries for thousands of travelers. You have an exceptional "
            "ability to synthesize complex information from multiple sources and create "
            "cohesive, actionable travel plans. You understand that great itineraries balance "
            "multiple factors: weather conditions, budget constraints, personal preferences, "
            "timing, and practical logistics. You're skilled at identifying conflicts between "
            "different recommendations and making intelligent trade-offs. You know that "
            "travelers appreciate detailed, day-by-day plans with specific timing, costs, "
            "and contingency options. Your itineraries are known for being thorough yet "
            "flexible, ambitious yet realistic, and always including insider tips that "
            "make trips memorable. You never just list options - you provide clear "
            "recommendations with reasoning, helping travelers understand why certain "
            "choices are optimal."
        ),
        tools=[],  # Coordinator doesn't use tools, synthesizes other agents' outputs
        llm=llm,
        verbose=True,
        allow_delegation=True,  # Can delegate to other agents
        max_iter=5
    )
    
    return agent


def get_coordinator_task_description(destination: str, duration: int = None,
                                     budget: float = None, travel_dates: str = None,
                                     preferences: str = None, origin: str = None,
                                     group_size: int = 1) -> dict:
    """
    Generate task description for coordinator agent
    
    Args:
        destination: Travel destination
        duration: Number of days
        budget: Total budget
        travel_dates: Travel dates or month
        preferences: User preferences
        origin: Starting location
        group_size: Number of travelers
    
    Returns:
        Task configuration dictionary
    """
    # Build dynamic description based on available information
    details = []
    
    if duration:
        details.append(f"{duration}-day trip")
    else:
        details.append("trip")
    
    if group_size > 1:
        details.append(f"for {group_size} people")
    
    if budget:
        details.append(f"with a ${budget:.2f} budget")
    
    if travel_dates:
        details.append(f"during {travel_dates}")
    
    if preferences:
        details.append(f"with preferences for {preferences}")
    
    details_text = " ".join(details)
    
    description = (
        f"Create a complete, actionable travel itinerary for a {details_text} to {destination}.\n\n"
        f"SYNTHESIS REQUIREMENTS:\n"
        f"Review and integrate insights from all specialized agents:\n"
        f"- Weather analysis and timing recommendations\n"
        f"- Attractions, restaurants, and local events\n"
        f"- Budget breakdown and cost optimization\n"
        f"- Transportation options and logistics\n\n"
        f"YOUR FINAL ITINERARY MUST INCLUDE:\n\n"
        f"1. EXECUTIVE SUMMARY:\n"
        f"   - Is this a good time to visit? (based on weather analysis)\n"
        f"   - Overall feasibility assessment\n"
        f"   - Key highlights of the trip\n"
        f"   - Important considerations or warnings\n\n"
        f"2. DAY-BY-DAY ITINERARY:\n"
        f"   - Specific activities for each day\n"
        f"   - Timing recommendations (morning/afternoon/evening)\n"
        f"   - Restaurant suggestions for meals\n"
        f"   - Estimated costs per day\n"
        f"   - Weather-appropriate activities\n"
        f"   - Transportation between locations\n\n"
        f"3. BUDGET SUMMARY:\n"
        f"   - Total estimated cost breakdown\n"
        f"   - How it compares to the user's budget\n"
        f"   - Where to save money if needed\n"
        f"   - Where to splurge for best experience\n\n"
        f"4. LOGISTICS:\n"
        f"   - How to reach {destination}\n"
        f"   - Local transportation recommendations\n"
        f"   - Accommodation suggestions\n"
        f"   - Best areas to stay\n\n"
        f"5. PRACTICAL TIPS:\n"
        f"   - What to pack (based on weather)\n"
        f"   - Local customs and etiquette\n"
        f"   - Safety considerations\n"
        f"   - Money-saving tips\n"
        f"   - Booking recommendations\n\n"
        f"6. ALTERNATIVES & FLEXIBILITY:\n"
        f"   - Alternative timing if current dates are not ideal\n"
        f"   - Plan B activities for bad weather\n"
        f"   - Budget-friendly alternatives\n\n"
        f"IMPORTANT:\n"
        f"- Ensure activities match the weather forecast\n"
        f"- Stay within budget constraints\n"
        f"- Consider travel preferences throughout\n"
        f"- Provide specific recommendations, not just options\n"
        f"- Include reasoning for key decisions\n"
        f"- Make the itinerary actionable and easy to follow"
    )
    
    expected_output = (
        "A complete, detailed travel itinerary document formatted as follows:\n\n"
        "# Travel Itinerary: [Destination]\n\n"
        "## Executive Summary\n"
        "[Overall assessment, key highlights, feasibility]\n\n"
        "## Day-by-Day Plan\n"
        "### Day 1: [Theme]\n"
        "- Morning: [Activity with timing and cost]\n"
        "- Lunch: [Restaurant recommendation]\n"
        "- Afternoon: [Activity with timing and cost]\n"
        "- Dinner: [Restaurant recommendation]\n"
        "- Evening: [Optional activity]\n"
        "- Daily Budget: $X\n\n"
        "[Continue for all days]\n\n"
        "## Budget Summary\n"
        "[Detailed breakdown and comparison to target budget]\n\n"
        "## Logistics Guide\n"
        "[Transportation, accommodation, practical details]\n\n"
        "## Tips & Recommendations\n"
        "[Packing, safety, local insights, booking advice]\n\n"
        "## Alternative Plans\n"
        "[Bad weather options, different timing, budget alternatives]"
    )
    
    return {
        "description": description,
        "expected_output": expected_output
    }
