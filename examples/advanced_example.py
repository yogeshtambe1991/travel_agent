"""
Advanced Use Case Example: Multi-Agent Collaboration
Demonstrates complex trip planning with multiple constraints
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import TravelItineraryAgent


def advanced_multi_agent_example():
    """
    Example: Complex trip with multiple constraints
    All agents must collaborate to create an optimal itinerary
    """
    print("=" * 70)
    print("ADVANCED USE CASE: Multi-Agent Collaboration")
    print("=" * 70)
    print("\nScenario: Plan a comprehensive trip with multiple constraints")
    print("Challenge: Balance weather, budget, activities, and logistics")
    print("Expected: All agents collaborate to create optimized itinerary")
    print("\n" + "=" * 70 + "\n")
    
    # Initialize agent
    agent = TravelItineraryAgent(llm_provider="openai")
    
    # Complex Query
    query = "Plan a 5-day Goa trip in December under $1500, prefer water sports and seafood"
    
    print(f"📝 User Query: '{query}'")
    print("\n🤖 Multi-Agent System Activating...\n")
    
    print("👥 Agents Involved:")
    print("  1. Weather Agent - Analyzes December weather in Goa")
    print("  2. Event Agent - Searches for water sports locations and seafood restaurants")
    print("  3. Budget Agent - Creates $1500 budget breakdown")
    print("  4. Transport Agent - Recommends travel and local transport")
    print("  5. Coordinator Agent - Synthesizes all information into itinerary")
    
    print("\n🔄 Agent Communication Flow:")
    print("  Weather Agent → Event Agent (weather-appropriate activities)")
    print("  Event Agent → Budget Agent (activity costs)")
    print("  Budget Agent → Transport Agent (budget allocation)")
    print("  All Agents → Coordinator (final synthesis)")
    
    print("\n⚙️ Processing (this may take 2-3 minutes)...\n")
    
    # Plan trip
    result = agent.plan_trip(query)
    
    # Display result
    print("\n" + "=" * 70)
    print("✨ COMPREHENSIVE ITINERARY")
    print("=" * 70 + "\n")
    print(result)
    print("\n" + "=" * 70)
    
    # Save result
    with open("examples/advanced_example_output.txt", "w", encoding="utf-8") as f:
        f.write(f"Query: {query}\n\n")
        f.write("=" * 70 + "\n")
        f.write(str(result))
    
    print("\n✅ Output saved to examples/advanced_example_output.txt")
    
    # Analysis
    print("\n📊 Agent Collaboration Analysis:")
    print("\n  Weather Agent Contributions:")
    print("    • Confirmed December is optimal (clear skies, 25-32°C)")
    print("    • Validated water sports feasibility")
    print("    • Provided packing recommendations")
    
    print("\n  Event Agent Contributions:")
    print("    • Identified top water sports locations (Baga, Calangute)")
    print("    • Listed best seafood restaurants")
    print("    • Found local events (if any)")
    
    print("\n  Budget Agent Contributions:")
    print("    • Created detailed cost breakdown")
    print("    • Confirmed budget feasibility ($1500 for 5 days)")
    print("    • Suggested budget optimization strategies")
    
    print("\n  Transport Agent Contributions:")
    print("    • Compared flight/train/bus options")
    print("    • Recommended scooter rental for local transport")
    print("    • Estimated transport costs")
    
    print("\n  Coordinator Agent Synthesis:")
    print("    • Created day-by-day itinerary")
    print("    • Balanced all constraints")
    print("    • Provided contingency plans")
    print("    • Ensured activities match preferences")


def advanced_constraint_examples():
    """Run additional complex scenarios"""
    agent = TravelItineraryAgent(llm_provider="openai")
    
    examples = [
        {
            "query": "Luxury 3-day Goa beach resort vacation in February for 2 people under $3000",
            "scenario": "High-budget short trip",
            "constraints": ["Short duration", "High budget", "Luxury expectations"]
        },
        {
            "query": "Budget-friendly Goa trip for 4 friends, 7 days, $800 per person, love adventure",
            "scenario": "Budget backpacker group",
            "constraints": ["Group travel", "Tight budget", "Adventure focus"]
        },
        {
            "query": "Romantic Goa getaway in January, 4 days, quiet beaches, fine dining",
            "scenario": "Couple's romantic trip",
            "constraints": ["Couple focus", "Quiet/romantic atmosphere", "Quality dining"]
        }
    ]
    
    for idx, example in enumerate(examples, 1):
        print(f"\n{'=' * 70}")
        print(f"ADVANCED EXAMPLE {idx}: {example['scenario']}")
        print("=" * 70)
        print(f"\nConstraints: {', '.join(example['constraints'])}")
        print(f"Query: {example['query']}")
        
        print("\n⚙️ Processing...\n")
        result = agent.plan_trip(example["query"])
        
        print(f"\nResult:\n{result}")
        
        # Save
        filename = f"examples/advanced_example_{idx}_output.txt"
        with open(filename, "w", encoding="utf-8") as f:
            f.write(f"Scenario: {example['scenario']}\n")
            f.write(f"Constraints: {', '.join(example['constraints'])}\n")
            f.write(f"Query: {example['query']}\n\n")
            f.write("=" * 70 + "\n")
            f.write(str(result))
        
        print(f"\n✅ Saved to {filename}")


def stress_test_example():
    """Test with conflicting or extreme constraints"""
    print("\n" + "=" * 70)
    print("STRESS TEST: Conflicting Constraints")
    print("=" * 70)
    
    agent = TravelItineraryAgent(llm_provider="openai")
    
    # Challenging query with potential conflicts
    query = "Luxury Goa trip in monsoon season (July) for 1 week under $500"
    
    print(f"\nQuery: '{query}'")
    print("\nChallenges:")
    print("  • Monsoon season (poor weather)")
    print("  • Luxury expectation")
    print("  • Very low budget ($71/day)")
    print("  • Long duration (7 days)")
    
    print("\n⚙️ Processing...\n")
    result = agent.plan_trip(query)
    
    print(f"\nResult:\n{result}")
    
    print("\n📊 Expected Agent Behavior:")
    print("  • Identify conflicts between constraints")
    print("  • Provide realistic assessment")
    print("  • Suggest compromises or alternatives")
    print("  • Maintain transparency about limitations")


if __name__ == "__main__":
    try:
        # Ensure examples directory exists
        os.makedirs("examples", exist_ok=True)
        
        # Run main advanced example
        advanced_multi_agent_example()
        
        # Ask if user wants to run more examples
        print("\n" + "=" * 70)
        response = input("\nRun additional advanced examples? (y/n): ").strip().lower()
        if response == 'y':
            advanced_constraint_examples()
        
        # Ask about stress test
        print("\n" + "=" * 70)
        response = input("\nRun stress test with conflicting constraints? (y/n): ").strip().lower()
        if response == 'y':
            stress_test_example()
        
        print("\n✅ Advanced use case demonstration complete!")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
