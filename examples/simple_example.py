"""
Simple Use Case Example: Weather-Based Adjustments
Demonstrates how the agent handles monsoon season planning
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import TravelItineraryAgent


def simple_weather_example():
    """
    Example: User wants to visit Goa in July (monsoon season)
    The agent should identify weather issues and suggest alternatives
    """
    print("=" * 70)
    print("SIMPLE USE CASE: Weather-Based Adjustments")
    print("=" * 70)
    print("\nScenario: Family wants to visit Goa in July")
    print("Challenge: July is monsoon season with heavy rainfall")
    print("Expected: Agent suggests indoor activities OR recommends better months")
    print("\n" + "=" * 70 + "\n")
    
    # Initialize agent
    agent = TravelItineraryAgent(llm_provider="openai")
    
    # Test Query
    query = "I want to visit Goa in July with my family"
    
    print(f"📝 User Query: '{query}'")
    print("\n🤖 Agent Processing...\n")
    
    # Plan trip
    result = agent.plan_trip(query)
    
    # Display result
    print("\n" + "=" * 70)
    print("✨ AGENT RESPONSE")
    print("=" * 70 + "\n")
    print(result)
    print("\n" + "=" * 70)
    
    # Save result
    with open("examples/simple_example_output.txt", "w", encoding="utf-8") as f:
        f.write(f"Query: {query}\n\n")
        f.write("=" * 70 + "\n")
        f.write(str(result))
    
    print("\n✅ Output saved to examples/simple_example_output.txt")
    
    # Expected behaviors
    print("\n📊 Expected Agent Behaviors:")
    print("  ✓ Weather Agent: Identifies July as monsoon season")
    print("  ✓ Event Agent: Suggests indoor attractions (museums, spice plantations)")
    print("  ✓ Coordinator: Provides two options:")
    print("     1. Indoor-focused itinerary for July")
    print("     2. Recommendation to visit in Dec-Feb instead")


def alternate_simple_examples():
    """Run additional simple examples"""
    agent = TravelItineraryAgent(llm_provider="openai")
    
    examples = [
        {
            "query": "Is December a good time to visit Goa?",
            "scenario": "User asking about optimal timing"
        },
        {
            "query": "Plan a Goa trip during monsoon season",
            "scenario": "User specifically wants monsoon trip"
        }
    ]
    
    for idx, example in enumerate(examples, 1):
        print(f"\n{'=' * 70}")
        print(f"ALTERNATE EXAMPLE {idx}: {example['scenario']}")
        print("=" * 70)
        
        result = agent.plan_trip(example["query"])
        
        print(f"\nQuery: {example['query']}")
        print(f"\nResult:\n{result}")
        
        # Save
        filename = f"examples/simple_example_{idx}_output.txt"
        with open(filename, "w", encoding="utf-8") as f:
            f.write(f"Scenario: {example['scenario']}\n")
            f.write(f"Query: {example['query']}\n\n")
            f.write("=" * 70 + "\n")
            f.write(str(result))
        
        print(f"\n✅ Saved to {filename}")


if __name__ == "__main__":
    try:
        # Ensure examples directory exists
        os.makedirs("examples", exist_ok=True)
        
        # Run main simple example
        simple_weather_example()
        
        # Ask if user wants to run more examples
        print("\n" + "=" * 70)
        response = input("\nRun additional simple examples? (y/n): ").strip().lower()
        if response == 'y':
            alternate_simple_examples()
        
        print("\n✅ Simple use case demonstration complete!")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
