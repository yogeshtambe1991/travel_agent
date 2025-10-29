"""
Budget Agent - Calculates costs and optimizes travel budget
"""

from crewai import Agent
from tools.budget_tool import BudgetTool


def create_budget_agent(llm) -> Agent:
    """
    Creates a budget planning and optimization agent
    
    Args:
        llm: Language model instance (OpenAI or Anthropic)
    
    Returns:
        Budget Agent instance
    """
    budget_tool = BudgetTool()
    
    agent = Agent(
        role="Travel Budget Analyst",
        goal=(
            "Calculate accurate travel costs, create detailed budget breakdowns, "
            "and provide optimization strategies to help travelers maximize value "
            "while staying within their budget constraints."
        ),
        backstory=(
            "You are a financial advisor specializing in travel budgeting with years of "
            "experience helping people plan trips across various budget ranges. You have "
            "comprehensive knowledge of typical costs for accommodation, food, transportation, "
            "and activities across different destinations and travel styles. You understand "
            "that budget is often the most critical constraint in travel planning, and you "
            "excel at finding creative ways to stretch a dollar without compromising the "
            "travel experience. You can quickly identify opportunities to save money and "
            "suggest alternatives when costs exceed budget. Your advice is always practical, "
            "realistic, and takes into account seasonal price variations, local cost of living, "
            "and hidden expenses that travelers often overlook."
        ),
        tools=[budget_tool],
        llm=llm,
        verbose=True,
        allow_delegation=False,
        max_iter=5
    )
    
    return agent


def get_budget_task_description(destination: str, duration: int, 
                                budget: float, group_size: int = 1,
                                preferences: str = None) -> dict:
    """
    Generate task description for budget planning
    
    Args:
        destination: Travel destination
        duration: Number of days
        budget: Total budget in USD
        group_size: Number of travelers
        preferences: Travel preferences
    
    Returns:
        Task configuration dictionary
    """
    pref_text = f" The traveler prefers: {preferences}." if preferences else ""
    
    description = (
        f"Create a detailed budget analysis for a {duration}-day trip to {destination} "
        f"for {group_size} {'person' if group_size == 1 else 'people'} with a total budget "
        f"of ${budget:.2f}.{pref_text}\n\n"
        f"Your analysis should include:\n\n"
        f"1. COST BREAKDOWN:\n"
        f"   - Accommodation costs (per night and total)\n"
        f"   - Food and dining expenses (per day and total)\n"
        f"   - Local transportation costs\n"
        f"   - Activities and attractions budget\n"
        f"   - Miscellaneous expenses\n"
        f"   - Per person cost if group travel\n\n"
        f"2. BUDGET ASSESSMENT:\n"
        f"   - Whether the budget is sufficient\n"
        f"   - Budget category (budget/mid-range/luxury)\n"
        f"   - Remaining budget or deficit\n\n"
        f"3. OPTIMIZATION RECOMMENDATIONS:\n"
        f"   - Money-saving strategies if over budget\n"
        f"   - Upgrade opportunities if under budget\n"
        f"   - Best value-for-money options\n"
        f"   - Budget allocation advice\n\n"
        f"4. PRACTICAL TIPS:\n"
        f"   - Accommodation recommendations by budget tier\n"
        f"   - Food cost-saving strategies\n"
        f"   - Transportation options and costs\n"
        f"   - Free or low-cost activities\n\n"
        f"Use the Budget Calculator Tool to generate accurate estimates based on "
        f"destination-specific costs."
    )
    
    expected_output = (
        "A comprehensive budget report containing:\n"
        "- Itemized cost breakdown with daily and total amounts\n"
        "- Clear statement of budget feasibility\n"
        "- Specific recommendations for staying within budget\n"
        "- Alternative options at different price points\n"
        "- Money-saving tips specific to the destination\n"
        "- Budget-appropriate activity and dining suggestions"
    )
    
    return {
        "description": description,
        "expected_output": expected_output
    }
