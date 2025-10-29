# Travel Itinerary Design Agent

An Agentic AI system that autonomously plans optimized travel itineraries using CrewAI framework with multi-agent collaboration.

## 🎯 Overview

This system uses multiple specialized AI agents that collaborate to create personalized travel itineraries based on:
- Weather conditions
- Budget constraints
- Local events and holidays
- Travel time and duration
- User preferences

## 🏗️ System Architecture

### Multi-Agent Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    User Input (Natural Language)            │
│              "Plan a trip to Goa in July under $2000"       │
└─────────────────────────────┬───────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│              Itinerary Coordinator Agent (Main)             │
│         • Orchestrates all agents                           │
│         • Makes final decisions                             │
│         • Generates complete itinerary                      │
└──────┬──────────────┬──────────────┬──────────────┬─────────┘
       │              │              │              │
       ▼              ▼              ▼              ▼
┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐
│ Weather  │  │  Event   │  │  Budget  │  │Transport │
│  Agent   │  │  Agent   │  │  Agent   │  │  Agent   │
└────┬─────┘  └────┬─────┘  └────┬─────┘  └────┬─────┘
     │             │             │             │
     ▼             ▼             ▼             ▼
┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐
│ Weather  │  │  Tavily  │  │  Budget  │  │Transport │
│   API    │  │ Web API  │  │Analysis  │  │Analysis  │
└──────────┘  └──────────┘  └──────────┘  └──────────┘
```

### Data Flow

1. **User Input** → Natural language query
2. **Coordinator Agent** → Parses intent and delegates tasks
3. **Specialized Agents** → Process in parallel:
   - Weather Agent: Fetch weather data, analyze conditions
   - Event Agent: Search for local events, holidays, attractions
   - Budget Agent: Calculate costs, optimize spending
   - Transport Agent: Recommend transport options
4. **Message Bus** → CrewAI's built-in task orchestration
5. **Coordinator Agent** → Synthesizes information
6. **Output** → Complete, optimized itinerary

## 📋 PEAS Framework

### Performance Measures
- **Accuracy**: Correctness of weather data and event information
- **Optimization**: Cost vs. experience balance
- **Relevance**: Itinerary matches user preferences
- **Adaptability**: Handles dynamic inputs (monsoon → indoor activities)
- **Completeness**: All aspects covered (stay, food, transport, activities)
- **User Satisfaction**: Easy to understand and execute

### Environment
- **Observable**: Weather APIs, event databases, pricing data
- **Dynamic**: Weather changes, event schedules, price fluctuations
- **Stochastic**: Uncertain conditions (weather forecasts, availability)
- **Sequential**: Multi-day planning with dependencies
- **Multi-agent**: Collaboration between specialized agents

### Actuators
- **Information Retrieval**: API calls to Weather API, Tavily
- **Data Processing**: LLM-based reasoning and analysis
- **Decision Making**: Route optimization, activity selection
- **Communication**: Inter-agent message passing via CrewAI
- **Output Generation**: Formatted itinerary with recommendations

### Sensors
- **Weather API**: Real-time and forecast weather data
- **Tavily API**: Web search for events, attractions, reviews
- **User Input Parser**: Natural language understanding
- **Budget Calculator**: Cost estimation and tracking
- **Date/Time Analyzer**: Seasonal analysis, holiday detection

## 🔄 Use Case Flows

### Simple Use Case: Weather-Based Adjustments

**Scenario**: User wants to visit Goa in July (monsoon season)

```
User Query: "I want to visit Goa in July with my family"

Step 1: Coordinator receives query
   └─> Extracts: Destination=Goa, Month=July, Group=Family

Step 2: Weather Agent analyzes
   └─> Fetches July weather for Goa
   └─> Identifies: Heavy rainfall, high humidity
   └─> Suggests: Indoor activities OR alternative months

Step 3: Event Agent searches
   └─> Finds: Indoor attractions (museums, spice plantations with tours)
   └─> Identifies: Fewer beach activities feasible

Step 4: Coordinator decides
   └─> Option A: Recommend indoor itinerary for July
   └─> Option B: Suggest Dec-Feb for beach experience
   └─> Provides both options with reasoning

Output: 
"July is monsoon season in Goa with heavy rainfall. 
Recommended alternatives:
1. Indoor-focused July itinerary (museums, spice tours, Portuguese architecture)
2. Beach-focused itinerary for Dec-Feb (optimal weather)"
```

### Advanced Use Case: Multi-Agent Collaboration

**Scenario**: Complex trip planning with multiple constraints

```
User Query: "Plan a 5-day Goa trip in December under $1500, 
            prefer water sports and seafood"

Step 1: Coordinator delegates tasks in parallel
   ├─> Weather Agent: Check December weather
   ├─> Event Agent: Find water sports, seafood restaurants, events
   ├─> Budget Agent: Calculate costs for 5 days
   └─> Transport Agent: Recommend travel options

Step 2: Agents execute and report back
   Weather Agent Report:
   - December: Excellent (25-32°C, low rainfall)
   - Best for: Beach activities, water sports
   
   Event Agent Report:
   - Water sports hubs: Baga Beach, Calangute
   - Seafood restaurants: Top 10 options
   - Events: Sunburn Festival (if dates align)
   
   Budget Agent Report:
   - Hotel: $400 (5 nights, mid-range)
   - Food: $300 ($60/day)
   - Activities: $300
   - Transport: $200
   - Total: $1200 (under budget)
   
   Transport Agent Report:
   - Flight vs Train vs Bus comparison
   - Local: Rent scooter ($10/day)

Step 3: Coordinator synthesizes
   └─> Cross-references all inputs
   └─> Resolves conflicts (budget vs. preferences)
   └─> Creates day-by-day itinerary
   └─> Adds contingency plans

Step 4: Output generation
   └─> Complete 5-day itinerary
   └─> Daily budget breakdown
   └─> Weather-aware scheduling
   └─> Booking recommendations
```

### Agent Collaboration Model

```
Message Bus (CrewAI Task Orchestration)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Coordinator Agent (Orchestrator)
   │
   ├─ Task 1 → Weather Agent
   │   ├─ Input: {destination, dates}
   │   ├─ Tool: WeatherAPI
   │   └─ Output: {conditions, recommendations}
   │
   ├─ Task 2 → Event Agent
   │   ├─ Input: {destination, dates, preferences}
   │   ├─ Tool: Tavily Search API
   │   └─ Output: {events, attractions, restaurants}
   │
   ├─ Task 3 → Budget Agent
   │   ├─ Input: {destination, duration, preferences}
   │   ├─ Tool: Budget Analysis
   │   └─ Output: {cost_breakdown, optimization}
   │
   └─ Task 4 → Final Synthesis
       ├─ Input: All agent outputs
       ├─ Process: LLM reasoning
       └─ Output: Complete itinerary
```

## 🤖 AI Approach

### LLM-Based Architecture

- **Primary Model**: OpenAI GPT-4 / Anthropic Claude Sonnet
- **Framework**: CrewAI for multi-agent orchestration
- **Reasoning**: Chain-of-thought prompting for complex decisions
- **Memory**: CrewAI's shared context for agent collaboration

### Agent Design

Each agent has:
- **Role**: Specialized expertise
- **Goal**: Specific objective
- **Backstory**: Context for decision-making
- **Tools**: API integrations
- **LLM**: GPT-4 or Claude Sonnet for reasoning

### Decision Making Process

1. **Intent Recognition**: Parse natural language input
2. **Task Decomposition**: Break into sub-tasks
3. **Parallel Execution**: Agents work simultaneously
4. **Information Synthesis**: Combine insights
5. **Constraint Satisfaction**: Apply user preferences
6. **Optimization**: Balance cost, time, experience
7. **Output Generation**: Natural language itinerary

## 🛡️ Ethical Considerations

### Data Privacy
- **No Personal Data Storage**: Queries processed in-memory
- **API Security**: Keys stored in environment variables
- **Minimal Data Collection**: Only trip-related information
- **Transparency**: Users informed about data usage

### Explainability
- **Reasoning Provided**: Why certain recommendations made
- **Alternative Options**: Multiple choices with trade-offs
- **Source Attribution**: Where information comes from
- **Confidence Levels**: Uncertainty communicated clearly

### Fairness & Bias
- **Diverse Options**: Budget-friendly to luxury
- **Accessibility**: Recommendations for different abilities
- **Cultural Sensitivity**: Respect local customs
- **No Discrimination**: Equal treatment for all users

### Safety
- **Weather Warnings**: Highlight risky conditions
- **Health Advisories**: Seasonal health considerations
- **Emergency Info**: Local emergency contacts
- **Scam Awareness**: Travel safety tips

## 🚀 Installation & Setup

### Prerequisites
- Python 3.12.7
- OpenAI API key
- Anthropic API key (optional)
- WeatherAPI key (free tier available)
- Tavily API key (free tier available)

### Installation

```bash
# Clone repository
git clone <repository-url>
cd travel_agent

# Install dependencies
pip install -r requirements.txt

# Setup environment variables
cp .env.example .env
# Edit .env and add your API keys
```

### Configuration

Edit `.env` file:
```env
OPENAI_API_KEY=your_openai_key
ANTHROPIC_API_KEY=your_anthropic_key
WEATHER_API_KEY=your_weatherapi_key
TAVILY_API_KEY=your_tavily_key
```

## 📖 Usage

### Simple Usage

```python
python main.py
```

Then enter your query in natural language:
```
Enter your travel query: I want to visit Goa in July with my family
```

### Example Queries

```
"Plan a trip to Goa in December under $2000"
"I want to visit Goa in July, is it a good time?"
"5-day beach vacation in Goa with water sports"
"Budget-friendly Goa trip for 3 people in winter"
"Romantic Goa getaway in February, prefer quiet beaches"
```

## 📁 Project Structure

```
travel_agent/
├── README.md                 # This file
├── ARCHITECTURE.md          # Detailed system architecture
├── requirements.txt         # Python dependencies
├── .env.example            # Environment variables template
├── main.py                 # Main application entry point
├── agents/
│   ├── __init__.py
│   ├── coordinator.py      # Main coordinator agent
│   ├── weather_agent.py    # Weather analysis agent
│   ├── event_agent.py      # Event & attraction agent
│   ├── budget_agent.py     # Budget optimization agent
│   └── transport_agent.py  # Transport recommendation agent
├── tools/
│   ├── __init__.py
│   ├── weather_tool.py     # WeatherAPI integration
│   ├── tavily_tool.py      # Tavily search integration
│   └── budget_tool.py      # Budget calculation utilities
├── docs/
│   ├── PEAS_FRAMEWORK.md   # Detailed PEAS analysis
│   ├── USE_CASES.md        # Use case scenarios
│   └── ETHICS.md           # Ethical considerations
└── examples/
    ├── simple_example.py   # Simple use case demo
    └── advanced_example.py # Advanced use case demo
```

## 🧪 Testing

```bash
# Run simple example
python examples/simple_example.py

# Run advanced example
python examples/advanced_example.py
```

## 📊 Evaluation Criteria Coverage

✅ **System Thinking**: Multi-agent architecture with clear sub-agents
✅ **Autonomy**: Agents make decisions based on real-time data
✅ **Technical Depth**: Integration with WeatherAPI, Tavily, LLMs
✅ **Reasoning**: Dynamic handling of weather, budget, events
✅ **Ethics & UX**: Privacy, explainability, personalization

## 🔧 Technical Stack

- **Framework**: CrewAI
- **LLMs**: OpenAI GPT-4, Anthropic Claude Sonnet
- **APIs**: WeatherAPI, Tavily Search
- **Language**: Python 3.12.7
- **Architecture**: Multi-agent collaborative system

## 📝 License

MIT License

## 🤝 Contributing

Contributions welcome! Please read the contributing guidelines first.

## 📧 Contact

For questions or feedback, please open an issue.
