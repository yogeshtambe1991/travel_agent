"""
Main application - Travel Itinerary Design Agent
Natural language interface for travel planning
"""

import os
import sys
import re
from datetime import datetime
from typing import Dict, Any, Optional
from dotenv import load_dotenv
from crewai import Crew, Task, Process
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic

from agents import (
    create_coordinator_agent,
    get_coordinator_task_description,
    create_weather_agent,
    get_weather_task_description,
    create_event_agent,
    get_event_task_description,
    create_budget_agent,
    get_budget_task_description,
    create_transport_agent,
    get_transport_task_description,
)


class TravelItineraryAgent:
    """Main travel itinerary planning system"""
    
    def __init__(self, llm_provider: str = "openai", model: str = None):
        """
        Initialize the travel agent system
        
        Args:
            llm_provider: "openai" or "anthropic"
            model: Specific model name (optional)
        """
        load_dotenv()
        
        # Verify API keys
        self._verify_api_keys()
        
        # Initialize LLM
        self.llm = self._initialize_llm(llm_provider, model)
        
        # Create agents
        self.coordinator = create_coordinator_agent(self.llm)
        self.weather_agent = create_weather_agent(self.llm)
        self.event_agent = create_event_agent(self.llm)
        self.budget_agent = create_budget_agent(self.llm)
        self.transport_agent = create_transport_agent(self.llm)
        
        print("✅ Travel Itinerary Agent initialized successfully!")
    
    def _verify_api_keys(self):
        """Verify required API keys are present"""
        required_keys = ["WEATHER_API_KEY", "TAVILY_API_KEY"]
        missing = [key for key in required_keys if not os.getenv(key)]
        
        if missing:
            print(f"⚠️  Warning: Missing API keys: {', '.join(missing)}")
            print("Some features may not work properly.")
        
        if not os.getenv("OPENAI_API_KEY") and not os.getenv("ANTHROPIC_API_KEY"):
            raise ValueError(
                "Either OPENAI_API_KEY or ANTHROPIC_API_KEY must be set in environment variables"
            )
    
    def _initialize_llm(self, provider: str, model: Optional[str]):
        """Initialize language model"""
        if provider == "openai":
            model = model or "gpt-4"
            if not os.getenv("OPENAI_API_KEY"):
                raise ValueError("OPENAI_API_KEY not found in environment variables")
            return ChatOpenAI(model=model, temperature=0.7)
        
        elif provider == "anthropic":
            model = model or "claude-3-5-sonnet-20241022"
            if not os.getenv("ANTHROPIC_API_KEY"):
                raise ValueError("ANTHROPIC_API_KEY not found in environment variables")
            return ChatAnthropic(model=model, temperature=0.7)
        
        else:
            raise ValueError(f"Unknown LLM provider: {provider}")
    
    def parse_query(self, query: str) -> Dict[str, Any]:
        """
        Parse natural language query to extract travel parameters
        
        Args:
            query: Natural language travel query
        
        Returns:
            Dictionary with parsed parameters
        """
        query_lower = query.lower()
        params = {
            "destination": None,
            "duration": None,
            "budget": None,
            "travel_dates": None,
            "preferences": None,
            "origin": None,
            "group_size": 1
        }
        
        # Extract destination (common patterns)
        dest_patterns = [
            r"(?:to|visit|trip to|traveling to|going to)\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)?)",
            r"^([A-Z][a-z]+(?:\s+[A-Z][a-z]+)?)\s+trip",
            r"in\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)?)",
        ]
        for pattern in dest_patterns:
            match = re.search(pattern, query)
            if match:
                params["destination"] = match.group(1)
                break
        
        # Extract duration
        duration_patterns = [
            r"(\d+)[\s-]day",
            r"for\s+(\d+)\s+days",
        ]
        for pattern in duration_patterns:
            match = re.search(pattern, query_lower)
            if match:
                params["duration"] = int(match.group(1))
                break
        
        # Extract budget
        budget_patterns = [
            r"\$(\d+(?:,\d{3})*(?:\.\d{2})?)",
            r"under\s+\$(\d+(?:,\d{3})*)",
            r"budget\s+(?:of\s+)?\$(\d+(?:,\d{3})*)",
        ]
        for pattern in budget_patterns:
            match = re.search(pattern, query)
            if match:
                budget_str = match.group(1).replace(",", "")
                params["budget"] = float(budget_str)
                break
        
        # Extract month/dates
        months = [
            "january", "february", "march", "april", "may", "june",
            "july", "august", "september", "october", "november", "december"
        ]
        for month in months:
            if month in query_lower:
                params["travel_dates"] = month.capitalize()
                # Try to extract year
                year_match = re.search(rf"{month}\s+(\d{{4}})", query_lower)
                if year_match:
                    params["travel_dates"] += f" {year_match.group(1)}"
                break
        
        # Extract group size
        group_patterns = [
            r"for\s+(\d+)\s+(?:people|persons|travelers|guests)",
            r"(\d+)\s+(?:people|persons|travelers|guests)",
            r"group\s+of\s+(\d+)",
        ]
        for pattern in group_patterns:
            match = re.search(pattern, query_lower)
            if match:
                params["group_size"] = int(match.group(1))
                break
        
        # Check for family/couple keywords
        if "family" in query_lower:
            params["group_size"] = max(params["group_size"], 3)
        elif "couple" in query_lower or "romantic" in query_lower:
            params["group_size"] = 2
        
        # Extract preferences (simple keyword matching)
        preference_keywords = [
            "beach", "water sports", "adventure", "culture", "history",
            "food", "seafood", "vegetarian", "nightlife", "relaxation",
            "shopping", "nature", "wildlife", "photography", "yoga",
            "quiet", "party", "luxury", "budget-friendly"
        ]
        found_prefs = [kw for kw in preference_keywords if kw in query_lower]
        if found_prefs:
            params["preferences"] = ", ".join(found_prefs)
        
        return params
    
    def plan_trip(self, query: str = None, **kwargs) -> str:
        """
        Main method to plan a trip
        
        Args:
            query: Natural language query (optional if kwargs provided)
            **kwargs: Direct parameters (destination, duration, budget, etc.)
        
        Returns:
            Complete itinerary as string
        """
        # Parse query or use provided parameters
        if query:
            params = self.parse_query(query)
            # Override with any explicitly provided kwargs
            params.update({k: v for k, v in kwargs.items() if v is not None})
        else:
            params = kwargs
        
        # Validate required parameters
        if not params.get("destination"):
            return "❌ Error: Destination is required. Please specify where you want to travel."
        
        destination = params["destination"]
        duration = params.get("duration") or 5  # Default 5 days
        budget = params.get("budget")
        travel_dates = params.get("travel_dates")
        preferences = params.get("preferences")
        origin = params.get("origin")
        group_size = params.get("group_size") or 1
        
        print(f"\n🌍 Planning your trip to {destination}...")
        print(f"📊 Parameters:")
        print(f"   • Duration: {duration} days")
        if budget:
            print(f"   • Budget: ${budget:.2f}")
        if travel_dates:
            print(f"   • Travel Dates: {travel_dates}")
        if preferences:
            print(f"   • Preferences: {preferences}")
        print(f"   • Group Size: {group_size}\n")
        
        # Create tasks for each agent
        tasks = []
        
        # Weather Task
        weather_task_desc = get_weather_task_description(destination, travel_dates)
        weather_task = Task(
            description=weather_task_desc["description"],
            expected_output=weather_task_desc["expected_output"],
            agent=self.weather_agent
        )
        tasks.append(weather_task)
        
        # Event Task
        event_task_desc = get_event_task_description(destination, preferences, travel_dates)
        event_task = Task(
            description=event_task_desc["description"],
            expected_output=event_task_desc["expected_output"],
            agent=self.event_agent,
            context=[weather_task]  # Can use weather info
        )
        tasks.append(event_task)
        
        # Budget Task (if budget specified)
        if budget:
            budget_task_desc = get_budget_task_description(
                destination, duration, budget, group_size, preferences
            )
            budget_task = Task(
                description=budget_task_desc["description"],
                expected_output=budget_task_desc["expected_output"],
                agent=self.budget_agent
            )
            tasks.append(budget_task)
        
        # Transport Task
        transport_task_desc = get_transport_task_description(
            origin or "unknown", destination, travel_dates,
            "budget" if budget and budget < 1000 else "mid-range"
        )
        transport_task = Task(
            description=transport_task_desc["description"],
            expected_output=transport_task_desc["expected_output"],
            agent=self.transport_agent
        )
        tasks.append(transport_task)
        
        # Coordinator Task (final synthesis)
        coordinator_task_desc = get_coordinator_task_description(
            destination, duration, budget, travel_dates, preferences, origin, group_size
        )
        coordinator_task = Task(
            description=coordinator_task_desc["description"],
            expected_output=coordinator_task_desc["expected_output"],
            agent=self.coordinator,
            context=tasks  # Gets all previous task outputs
        )
        tasks.append(coordinator_task)
        
        # Create and run crew
        crew = Crew(
            agents=[
                self.weather_agent,
                self.event_agent,
                self.budget_agent,
                self.transport_agent,
                self.coordinator
            ],
            tasks=tasks,
            process=Process.sequential,
            verbose=True
        )
        
        print("\n🚀 Starting multi-agent planning process...\n")
        result = crew.kickoff()
        
        return result


def main():
    """Main CLI interface"""
    print("=" * 70)
    print("🌴 Welcome to AI Travel Itinerary Planner 🌴")
    print("=" * 70)
    print("\nThis intelligent system uses multiple AI agents to plan your perfect trip!")
    print("\nExample queries:")
    print('  • "Plan a 5-day trip to Goa in December under $2000"')
    print('  • "I want to visit Goa in July with my family"')
    print('  • "Beach vacation in Goa, prefer water sports and seafood"')
    print('  • "Budget-friendly Goa trip for 3 people"')
    print("\n" + "=" * 70 + "\n")
    
    # Initialize agent (you can change to "anthropic" if preferred)
    try:
        agent = TravelItineraryAgent(llm_provider="openai")
    except ValueError as e:
        print(f"❌ Error: {e}")
        print("\nPlease set up your API keys in the .env file.")
        return
    
    # Interactive mode
    while True:
        try:
            query = input("\n📝 Enter your travel query (or 'quit' to exit): ").strip()
            
            if query.lower() in ['quit', 'exit', 'q']:
                print("\n👋 Thank you for using AI Travel Itinerary Planner!")
                break
            
            if not query:
                continue
            
            # Plan the trip
            result = agent.plan_trip(query)
            
            print("\n" + "=" * 70)
            print("✨ YOUR PERSONALIZED TRAVEL ITINERARY ✨")
            print("=" * 70 + "\n")
            print(result)
            print("\n" + "=" * 70 + "\n")
            
            # Option to save
            save = input("💾 Would you like to save this itinerary? (y/n): ").strip().lower()
            if save == 'y':
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"itinerary_{timestamp}.txt"
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(str(result))
                print(f"✅ Itinerary saved to {filename}")
        
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}")
            print("Please try again with a different query.")


if __name__ == "__main__":
    main()
