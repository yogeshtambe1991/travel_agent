"""
Tavily Search Tool for CrewAI agents
Integrates with Tavily API for web search and information retrieval
"""

import os
import requests
from typing import Dict, Any, Optional
from pydantic import Field, BaseModel
from crewai.tools import BaseTool


class TavilySearchTool(BaseTool):
    name: str = "Tavily Web Search Tool"
    description: str = (
        "Searches the web for travel information including attractions, events, "
        "restaurants, hotels, and local insights. "
        "Input should be a search query related to travel planning. "
        "Returns relevant, up-to-date information from across the web."
    )

    # ✅ Declare fields explicitly so Pydantic allows them
    api_key: str = Field(default_factory=lambda: os.getenv("TAVILY_API_KEY"))
    api_url: str = "https://api.tavily.com/search"

    def _run(self, query: str, search_depth: str = "basic", max_results: int = 5) -> str:
        """Run the Tavily web search"""
        try:
            if not self.api_key:
                raise ValueError("TAVILY_API_KEY not found in environment variables")

            results = self._search(query, search_depth, max_results)
            return self._format_results(results, query)

        except Exception as e:
            return f"Error performing search: {str(e)}"

    def _search(self, query: str, search_depth: str = "basic", max_results: int = 5) -> Dict[str, Any]:
        """Execute Tavily search"""
        payload = {
            "api_key": self.api_key,
            "query": query,
            "search_depth": search_depth,
            "max_results": max_results,
            "include_answer": True,
            "include_images": False,
            "include_raw_content": False,
        }
        response = requests.post(self.api_url, json=payload, timeout=30)
        response.raise_for_status()
        return response.json()

    def _format_results(self, results: Dict[str, Any], query: str) -> str:
        """Format search results into readable string"""
        output = [f"=== Search Results for: {query} ===\n"]

        if "answer" in results and results["answer"]:
            output.append("📝 Summary Answer:")
            output.append(results["answer"])
            output.append("")

        if "results" in results and results["results"]:
            output.append("🔍 Detailed Results:\n")
            for idx, result in enumerate(results["results"], 1):
                title = result.get("title", "No title")
                url = result.get("url", "")
                content = result.get("content", "")
                score = result.get("score", 0)
                output.append(f"{idx}. {title}")
                output.append(f"   Relevance: {score:.2f}")
                if content:
                    preview = content[:300] + "..." if len(content) > 300 else content
                    output.append(f"   {preview}")
                output.append(f"   Source: {url}\n")
        return "\n".join(output)


# === Specialized Wrappers ===

class AttractionSearchSchema(BaseModel):
    """Input schema for Attraction Search Tool"""
    destination: str = Field(..., description="Destination name to search for attractions")
    preferences: Optional[str] = Field(None, description="Optional preferences for types of attractions")


class AttractionSearchTool(BaseTool):
    name: str = "Attraction Search Tool"
    description: str = (
        "Searches for top tourist attractions, landmarks, and points of interest "
        "in a destination. Input should be destination name, optionally with preferences."
    )
    args_schema: type[BaseModel] = AttractionSearchSchema
    tavily_tool: TavilySearchTool = Field(default_factory=TavilySearchTool)

    def _run(self, destination: str, preferences: Optional[str] = None) -> str:
        """Search for attractions in a destination"""
        query = f"top tourist attractions and things to do in {destination}"
        if preferences:
            query += f" {preferences}"
        return self.tavily_tool._run(query, search_depth="advanced", max_results=7)


class RestaurantSearchSchema(BaseModel):
    """Input schema for Restaurant Search Tool"""
    destination: str = Field(..., description="Destination name to search for restaurants")
    cuisine: Optional[str] = Field(None, description="Optional cuisine type preference")


class RestaurantSearchTool(BaseTool):
    name: str = "Restaurant Search Tool"
    description: str = (
        "Searches for restaurants, cafes, and dining options in a destination. "
        "Input should be destination name, optionally with cuisine type."
    )
    args_schema: type[BaseModel] = RestaurantSearchSchema
    tavily_tool: TavilySearchTool = Field(default_factory=TavilySearchTool)

    def _run(self, destination: str, cuisine: Optional[str] = None) -> str:
        """Search for restaurants in a destination"""
        query = f"best restaurants and dining in {destination}"
        if cuisine:
            query += f" {cuisine} cuisine"
        return self.tavily_tool._run(query, search_depth="basic", max_results=5)


class EventSearchSchema(BaseModel):
    """Input schema for Event Search Tool"""
    destination: str = Field(..., description="Destination name to search for events")
    month: Optional[str] = Field(None, description="Optional month for events")
    year: Optional[str] = Field(None, description="Optional year for events")


class EventSearchTool(BaseTool):
    name: str = "Event Search Tool"
    description: str = (
        "Searches for events, festivals, and happenings in a destination. "
        "Input should be destination name, optionally with month and year."
    )
    args_schema: type[BaseModel] = EventSearchSchema
    tavily_tool: TavilySearchTool = Field(default_factory=TavilySearchTool)

    def _run(self, destination: str, month: Optional[str] = None, year: Optional[str] = None) -> str:
        """Search for events in a destination"""
        query = f"events festivals and holidays in {destination}"
        if month:
            query += f" {month}"
        if year:
            query += f" {year}"
        return self.tavily_tool._run(query, search_depth="basic", max_results=5)


class TravelTipsTool(BaseTool):
    name: str = "Travel Tips Tool"
    description: str = (
        "Provides practical travel tips, safety advice, and local customs."
    )
    tavily_tool: TavilySearchTool = Field(default_factory=TavilySearchTool)

    def _run(self, destination: str) -> str:
        query = f"travel tips and local customs in {destination}"
        return self.tavily_tool._run(query, search_depth="basic", max_results=5)
