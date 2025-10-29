"""
Budget calculation and optimization tools
"""

from typing import Dict, Any, Optional, List
from pydantic import Field, BaseModel
from crewai.tools import BaseTool
from typing import ClassVar


class BudgetToolSchema(BaseModel):
    """Input schema for Budget Tool"""
    destination: str = Field(..., description="Destination name")
    days: int = Field(..., description="Number of days")
    budget: Optional[float] = Field(None, description="Total budget in USD (optional - will estimate if not provided)")
    group_size: int = Field(1, description="Number of people traveling")
    preferences: Optional[str] = Field(None, description="Optional activity preferences")


class BudgetTool(BaseTool):
    name: str = "Budget Calculator Tool"
    description: str = (
        "Calculates and optimizes travel budget based on destination, duration, "
        "accommodation type, and preferences. "
        "Provides cost breakdown and suggestions for budget optimization. "
        "Input should include destination, number of days, and budget range."
    )
    args_schema: type[BaseModel] = BudgetToolSchema
    
    # Average daily costs by destination (in USD)
    DESTINATION_COSTS: ClassVar[dict] = {
        "goa": {
            "budget": {"accommodation": 20, "food": 15, "transport": 10, "activities": 15},
            "mid": {"accommodation": 50, "food": 30, "transport": 20, "activities": 40},
            "luxury": {"accommodation": 150, "food": 60, "transport": 40, "activities": 100}
        },
        "mumbai": {
            "budget": {"accommodation": 30, "food": 20, "transport": 15, "activities": 20},
            "mid": {"accommodation": 80, "food": 40, "transport": 25, "activities": 50},
            "luxury": {"accommodation": 200, "food": 80, "transport": 50, "activities": 150}
        },
        "default": {
            "budget": {"accommodation": 25, "food": 18, "transport": 12, "activities": 20},
            "mid": {"accommodation": 60, "food": 35, "transport": 22, "activities": 45},
            "luxury": {"accommodation": 180, "food": 70, "transport": 45, "activities": 120}
        }
    }
    
    def _run(self, destination: str, days: int, budget: Optional[float] = None, 
             group_size: int = 1, preferences: Optional[str] = None) -> str:
        """
        Calculate travel budget breakdown
        
        Args:
            destination: Destination name
            days: Number of days
            budget: Total budget in USD (optional - will provide estimates if not specified)
            group_size: Number of people (default: 1)
            preferences: Activity preferences (default: empty string)
        
        Returns:
            Formatted budget breakdown and recommendations
        """
        try:
            # If no budget specified, create estimates for all categories
            if budget is None:
                return self._generate_budget_estimates(destination, days, group_size, preferences)
            
            # Determine budget category
            daily_budget = budget / days / group_size
            category = self._determine_budget_category(daily_budget)
            
            # Get cost estimates
            costs = self._get_destination_costs(destination.lower(), category)
            
            # Calculate breakdown
            breakdown = self._calculate_breakdown(costs, days, group_size, budget)
            
            # Generate recommendations
            recommendations = self._generate_budget_recommendations(
                breakdown, budget, daily_budget, category, preferences
            )
            
            # Format output
            result = self._format_budget_output(
                destination, days, group_size, budget, breakdown, 
                recommendations, category
            )
            
            return result
            
        except Exception as e:
            return f"Error calculating budget: {str(e)}"
    
    def _generate_budget_estimates(self, destination: str, days: int, 
                                   group_size: int, preferences: Optional[str]) -> str:
        """Generate budget estimates for all three categories when no budget is specified"""
        output = []
        
        output.append(f"=== Budget Estimates for {destination} ===")
        output.append(f"Duration: {days} days")
        output.append(f"Group Size: {group_size} {'person' if group_size == 1 else 'people'}")
        output.append("")
        output.append("Since no specific budget was provided, here are estimates for different budget levels:")
        output.append("")
        
        # Generate estimates for all three categories
        for category in ["budget", "mid", "luxury"]:
            costs = self._get_destination_costs(destination.lower(), category)
            
            # Calculate totals
            daily_accommodation = costs["accommodation"]
            daily_food = costs["food"] * group_size
            daily_transport = costs["transport"] * group_size
            daily_activities = costs["activities"] * group_size
            
            daily_total = daily_accommodation + daily_food + daily_transport + daily_activities
            trip_subtotal = daily_total * days
            miscellaneous = trip_subtotal * 0.1
            total = trip_subtotal + miscellaneous
            per_person = total / group_size
            
            output.append(f"{'='*50}")
            output.append(f"💰 {category.upper()} OPTION")
            output.append(f"{'='*50}")
            output.append(f"Daily Cost per Person: ${daily_total/group_size:.2f}")
            output.append(f"Total Trip Cost: ${total:.2f}")
            output.append(f"Cost per Person: ${per_person:.2f}")
            output.append("")
            output.append("Breakdown:")
            output.append(f"  • Accommodation: ${daily_accommodation * days:.2f} (${daily_accommodation:.2f}/night)")
            output.append(f"  • Food: ${daily_food * days:.2f} (${daily_food:.2f}/day for group)")
            output.append(f"  • Transport: ${daily_transport * days:.2f} (${daily_transport:.2f}/day for group)")
            output.append(f"  • Activities: ${daily_activities * days:.2f} (${daily_activities:.2f}/day for group)")
            output.append(f"  • Miscellaneous: ${miscellaneous:.2f}")
            output.append("")
            
            # Add category-specific descriptions
            if category == "budget":
                output.append("What to expect:")
                output.append("  ✓ Hostels or budget guesthouses")
                output.append("  ✓ Local food and street eats")
                output.append("  ✓ Public transport or bike rental")
                output.append("  ✓ Free beaches and markets")
            elif category == "mid":
                output.append("What to expect:")
                output.append("  ✓ 3-star hotels or beach resorts")
                output.append("  ✓ Mix of local and tourist restaurants")
                output.append("  ✓ Scooter rental or occasional taxis")
                output.append("  ✓ Water sports and guided tours")
            else:
                output.append("What to expect:")
                output.append("  ✓ 5-star resorts or boutique hotels")
                output.append("  ✓ Fine dining experiences")
                output.append("  ✓ Private transport")
                output.append("  ✓ Premium activities and spa")
            output.append("")
        
        # Add recommendations based on preferences
        if preferences:
            output.append(f"{'='*50}")
            output.append(f"💡 Based on your preferences ({preferences}):")
            output.append(f"{'='*50}")
            
            prefs_lower = preferences.lower()
            if "water" in prefs_lower or "beach" in prefs_lower:
                output.append("• Add $30-50 per water sports activity")
                output.append("• Consider beach-front accommodation (+$20-40/night)")
            if "food" in prefs_lower or "seafood" in prefs_lower:
                output.append("• Allocate extra $10-20/day for specialty dining")
            if "adventure" in prefs_lower:
                output.append("• Budget $40-80/day for adventure activities")
            output.append("")
        
        output.append("💡 RECOMMENDATION:")
        mid_costs = self._get_destination_costs(destination.lower(), "mid")
        recommended_daily = (mid_costs["accommodation"] + 
                           (mid_costs["food"] + mid_costs["transport"] + mid_costs["activities"]) * group_size)
        recommended_total = recommended_daily * days * 1.1  # Add 10% buffer
        output.append(f"For a comfortable trip, plan for ${recommended_total:.2f} total (${recommended_total/group_size:.2f} per person)")
        
        return "\n".join(output)
    
    def _determine_budget_category(self, daily_budget: float) -> str:
        """Determine budget category based on daily budget per person"""
        if daily_budget < 50:
            return "budget"
        elif daily_budget < 150:
            return "mid"
        else:
            return "luxury"
    
    def _get_destination_costs(self, destination: str, category: str) -> Dict[str, float]:
        """Get average costs for destination and category"""
        # Try to find destination-specific costs
        for key in self.DESTINATION_COSTS:
            if key in destination:
                return self.DESTINATION_COSTS[key][category]
        
        # Fall back to default costs
        return self.DESTINATION_COSTS["default"][category]
    
    def _calculate_breakdown(self, costs: Dict[str, float], days: int, 
                            group_size: int, budget: float) -> Dict[str, Any]:
        """Calculate detailed cost breakdown"""
        # Calculate base costs
        daily_accommodation = costs["accommodation"]
        daily_food = costs["food"] * group_size
        daily_transport = costs["transport"] * group_size
        daily_activities = costs["activities"] * group_size
        
        total_accommodation = daily_accommodation * days
        total_food = daily_food * days
        total_transport = daily_transport * days
        total_activities = daily_activities * days
        
        subtotal = total_accommodation + total_food + total_transport + total_activities
        
        # Add miscellaneous (10% of subtotal)
        miscellaneous = subtotal * 0.1
        
        # Calculate total
        estimated_total = subtotal + miscellaneous
        
        # Calculate per person
        per_person_total = estimated_total / group_size
        
        return {
            "accommodation": {
                "daily": daily_accommodation,
                "total": total_accommodation
            },
            "food": {
                "daily": daily_food,
                "total": total_food
            },
            "transport": {
                "daily": daily_transport,
                "total": total_transport
            },
            "activities": {
                "daily": daily_activities,
                "total": total_activities
            },
            "miscellaneous": miscellaneous,
            "estimated_total": estimated_total,
            "per_person": per_person_total,
            "budget": budget,
            "difference": budget - estimated_total,
            "within_budget": budget >= estimated_total
        }
    
    def _generate_budget_recommendations(self, breakdown: Dict[str, Any], 
                                        budget: float, daily_budget: float,
                                        category: str, preferences: Optional[str]) -> List[str]:
        """Generate budget optimization recommendations"""
        recommendations = []
        
        difference = breakdown["difference"]
        
        if breakdown["within_budget"]:
            if difference > budget * 0.2:  # More than 20% under budget
                recommendations.append(
                    f"💰 You have ${difference:.2f} extra in your budget! "
                    "Consider upgrading accommodation or adding premium activities."
                )
            else:
                recommendations.append(
                    "✅ Budget is well-balanced for your trip!"
                )
        else:
            recommendations.append(
                f"⚠️ Estimated costs exceed budget by ${abs(difference):.2f}. "
                "Consider these adjustments:"
            )
            recommendations.append("   • Choose budget-friendly accommodation (hostels, guesthouses)")
            recommendations.append("   • Eat at local restaurants instead of tourist areas")
            recommendations.append("   • Use public transport or rent a scooter")
            recommendations.append("   • Select free/low-cost activities (beaches, hiking, markets)")
        
        # Category-specific tips
        if category == "budget":
            recommendations.append("\n💡 Budget Travel Tips:")
            recommendations.append("   • Stay in hostels or budget hotels")
            recommendations.append("   • Eat street food and local eateries")
            recommendations.append("   • Use shared transport or rent a bike")
            recommendations.append("   • Free activities: beaches, temples, markets")
        elif category == "mid":
            recommendations.append("\n💡 Mid-Range Travel Tips:")
            recommendations.append("   • Book mid-range hotels or beach resorts")
            recommendations.append("   • Mix of local and tourist restaurants")
            recommendations.append("   • Rent a scooter or hire cab occasionally")
            recommendations.append("   • Include water sports and guided tours")
        else:
            recommendations.append("\n💡 Luxury Travel Tips:")
            recommendations.append("   • 5-star resorts or boutique hotels")
            recommendations.append("   • Fine dining and beachfront restaurants")
            recommendations.append("   • Private cab or car rental")
            recommendations.append("   • Premium activities: yacht, spa, premium tours")
        
        # Preferences-based recommendations
        if preferences:
            prefs_lower = preferences.lower()
            if "beach" in prefs_lower or "water" in prefs_lower:
                recommendations.append("\n🏖️ Beach/Water Activities Budget:")
                recommendations.append("   • Water sports: $30-50 per activity")
                recommendations.append("   • Scuba diving: $50-100 per dive")
                recommendations.append("   • Boat tours: $20-40 per person")
            
            if "food" in prefs_lower or "culinary" in prefs_lower:
                recommendations.append("\n🍽️ Food Experience Budget:")
                recommendations.append("   • Cooking classes: $30-50")
                recommendations.append("   • Food tours: $40-60")
                recommendations.append("   • Fine dining: $30-50 per meal")
        
        return recommendations
    
    def _format_budget_output(self, destination: str, days: int, group_size: int,
                             budget: float, breakdown: Dict[str, Any],
                             recommendations: List[str], category: str) -> str:
        """Format budget information into readable string"""
        output = []
        
        output.append(f"=== Budget Analysis for {destination} ===")
        output.append(f"Duration: {days} days")
        output.append(f"Group Size: {group_size} {'person' if group_size == 1 else 'people'}")
        output.append(f"Total Budget: ${budget:.2f}")
        output.append(f"Budget Category: {category.title()}")
        output.append("")
        
        output.append("💵 Cost Breakdown:")
        output.append(f"Accommodation: ${breakdown['accommodation']['total']:.2f} "
                     f"(${breakdown['accommodation']['daily']:.2f}/night)")
        output.append(f"Food: ${breakdown['food']['total']:.2f} "
                     f"(${breakdown['food']['daily']:.2f}/day)")
        output.append(f"Local Transport: ${breakdown['transport']['total']:.2f} "
                     f"(${breakdown['transport']['daily']:.2f}/day)")
        output.append(f"Activities: ${breakdown['activities']['total']:.2f} "
                     f"(${breakdown['activities']['daily']:.2f}/day)")
        output.append(f"Miscellaneous: ${breakdown['miscellaneous']:.2f}")
        output.append(f"\n{'='*50}")
        output.append(f"Estimated Total: ${breakdown['estimated_total']:.2f}")
        output.append(f"Per Person: ${breakdown['per_person']:.2f}")
        
        if breakdown['within_budget']:
            output.append(f"Remaining: ${breakdown['difference']:.2f} ✅")
        else:
            output.append(f"Over Budget: ${abs(breakdown['difference']):.2f} ⚠️")
        
        output.append("")
        output.append("📊 Recommendations:")
        output.extend(recommendations)
        
        return "\n".join(output)


# Convenience function
def calculate_budget(destination: str, days: int, budget: float, 
                    group_size: int = 1, preferences: str = "") -> str:
    """Calculate travel budget"""
    tool = BudgetTool()
    return tool._run(destination, days, budget, group_size, preferences)
