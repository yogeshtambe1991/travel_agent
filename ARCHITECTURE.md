# System Architecture - Travel Itinerary Design Agent

## Architecture Overview

The system follows a **hierarchical multi-agent architecture** where a coordinator agent orchestrates specialized sub-agents to collaboratively plan travel itineraries.

## Control Flow Diagram

```
┌───────────────────────────────────────────────────────────────────┐
│                         USER INTERFACE                            │
│                    Natural Language Input                         │
└─────────────────────────────┬─────────────────────────────────────┘
                              │
                              ▼
┌───────────────────────────────────────────────────────────────────┐
│                    CREWAI ORCHESTRATION LAYER                     │
│                                                                   │
│  ┌─────────────────────────────────────────────────────────┐    │
│  │         ITINERARY COORDINATOR AGENT (Manager)           │    │
│  │  • Parses user intent                                   │    │
│  │  • Delegates tasks to specialized agents                │    │
│  │  • Synthesizes responses                                │    │
│  │  • Makes final decisions                                │    │
│  │  • Generates complete itinerary                         │    │
│  └──────────┬────────────┬────────────┬────────────┬───────┘    │
│             │            │            │            │             │
│             ▼            ▼            ▼            ▼             │
│    ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌──────────┐│
│    │   Weather   │ │    Event    │ │   Budget    │ │Transport ││
│    │    Agent    │ │    Agent    │ │    Agent    │ │  Agent   ││
│    └──────┬──────┘ └──────┬──────┘ └──────┬──────┘ └────┬─────┘│
│           │               │               │             │       │
└───────────┼───────────────┼───────────────┼─────────────┼───────┘
            │               │               │             │
            ▼               ▼               ▼             ▼
┌─────────────────────────────────────────────────────────────────┐
│                        TOOL LAYER                               │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐       │
│  │ Weather  │  │  Tavily  │  │  Budget  │  │Transport │       │
│  │   Tool   │  │   Tool   │  │   Tool   │  │   Tool   │       │
│  └────┬─────┘  └────┬─────┘  └────┬─────┘  └────┬─────┘       │
└───────┼─────────────┼─────────────┼─────────────┼──────────────┘
        │             │             │             │
        ▼             ▼             ▼             ▼
┌─────────────────────────────────────────────────────────────────┐
│                      EXTERNAL SERVICES                          │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐       │
│  │ Weather  │  │  Tavily  │  │   LLM    │  │ Internal │       │
│  │   API    │  │ Web API  │  │Knowledge │  │  Logic   │       │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘       │
└─────────────────────────────────────────────────────────────────┘
```

## Data Flow

### Input Processing
1. User provides natural language query
2. Coordinator Agent parses intent using LLM
3. Extracts key parameters:
   - Destination
   - Dates/Duration
   - Budget
   - Preferences (activities, food, accommodation)
   - Group size/type

### Task Delegation
4. Coordinator creates tasks for specialized agents
5. Tasks executed in parallel or sequential based on dependencies
6. Each agent accesses specialized tools

### Information Gathering
7. **Weather Agent**:
   - Calls WeatherAPI with destination and dates
   - Analyzes conditions (temperature, rainfall, humidity)
   - Generates recommendations

8. **Event Agent**:
   - Uses Tavily API to search web
   - Finds attractions, events, restaurants
   - Filters by preferences and dates

9. **Budget Agent**:
   - Calculates accommodation costs
   - Estimates food and activity expenses
   - Optimizes based on budget constraint

10. **Transport Agent**:
    - Analyzes travel options
    - Recommends best mode (flight/train/bus)
    - Suggests local transportation

### Synthesis
11. Coordinator receives all agent outputs
12. LLM performs reasoning:
    - Cross-validates information
    - Resolves conflicts
    - Applies constraints
    - Optimizes for user preferences

13. Generates day-by-day itinerary
14. Adds explanations and alternatives

### Output
15. Returns formatted itinerary in natural language
16. Includes reasoning for recommendations
17. Provides alternatives and trade-offs

## Agent Specifications

### Coordinator Agent
- **Role**: Travel Planning Manager
- **Goal**: Create optimal itinerary meeting all constraints
- **Capabilities**:
  - Intent understanding
  - Task orchestration
  - Conflict resolution
  - Decision synthesis
- **LLM**: GPT-4 or Claude Sonnet

### Weather Agent
- **Role**: Weather Analyst
- **Goal**: Provide accurate weather insights
- **Tools**: WeatherAPI integration
- **Outputs**: 
  - Current and forecast weather
  - Seasonal recommendations
  - Activity suitability

### Event Agent
- **Role**: Local Expert
- **Goal**: Find best attractions and events
- **Tools**: Tavily web search
- **Outputs**:
  - Tourist attractions
  - Local events
  - Restaurants
  - Cultural experiences

### Budget Agent
- **Role**: Financial Advisor
- **Goal**: Optimize spending
- **Tools**: Budget calculation logic
- **Outputs**:
  - Cost breakdown
  - Budget optimization
  - Value recommendations

### Transport Agent
- **Role**: Travel Logistics Expert
- **Goal**: Recommend best transport
- **Tools**: Transport analysis
- **Outputs**:
  - Inter-city options
  - Local transport
  - Cost and time comparisons

## Communication Protocol

### Message Format (CrewAI Tasks)
```python
{
    "task_id": "unique_id",
    "agent": "agent_name",
    "input": {
        "destination": "Goa",
        "dates": "2024-12-01 to 2024-12-05",
        "budget": 2000,
        "preferences": ["beach", "water sports"]
    },
    "context": [...],  # Previous task outputs
    "expected_output": "description"
}
```

### Inter-Agent Communication
- **Mechanism**: CrewAI's task context sharing
- **Flow**: Sequential task execution with shared context
- **Coordination**: Coordinator manages task dependencies

## Scalability Considerations

### Horizontal Scaling
- Add new specialized agents (e.g., Food Agent, Adventure Agent)
- Each agent can be independently developed
- Modular tool system

### Performance Optimization
- Parallel API calls where possible
- Caching weather and static data
- Rate limiting for external APIs

### Extensibility
- Plugin architecture for new tools
- Easy to add new LLM providers
- Configurable agent behaviors

## Error Handling

### API Failures
- Graceful degradation
- Fallback to cached data or general knowledge
- Clear error messages to user

### Invalid Inputs
- Input validation
- Clarification requests
- Default values for missing parameters

### Agent Failures
- Retry mechanisms
- Alternative agent activation
- Coordinator makes best effort with available data

## Security Architecture

### API Key Management
- Environment variables
- No hardcoding
- Secure storage recommendations

### Data Privacy
- No persistence of user data
- In-memory processing only
- API calls over HTTPS

### Rate Limiting
- Respect API quotas
- Implement backoff strategies
- User notification on limits
