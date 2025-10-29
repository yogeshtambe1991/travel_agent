# Testing Guide - Travel Itinerary Design Agent

## Overview

This guide provides instructions for testing and validating the Travel Itinerary Design Agent system.

---

## Pre-Testing Setup

### 1. Verify Installation

```bash
python verify_setup.py
```

This will check:
- Python version (3.10+)
- All dependencies installed
- API keys configured
- Project structure complete
- Module imports working

### 2. Configure Test Environment

Ensure your `.env` file has all required API keys:
```env
OPENAI_API_KEY=your_key_here
WEATHER_API_KEY=your_key_here
TAVILY_API_KEY=your_key_here
```

---

## Testing Levels

### Level 1: Component Testing (Individual Tools)

#### Test Weather Tool

```python
# Test file: test_weather_tool.py
from tools.weather_tool import WeatherTool

tool = WeatherTool()

# Test current weather
result = tool._run("Goa, India")
print(result)

# Test forecast
result = tool._run("Goa, India", "2025-12-01", "2025-12-05")
print(result)
```

**Expected Output**: Weather data with temperature, conditions, and recommendations

#### Test Tavily Tool

```python
# Test file: test_tavily_tool.py
from tools.tavily_tool import AttractionSearchTool, RestaurantSearchTool

# Test attractions
attr_tool = AttractionSearchTool()
result = attr_tool._run("Goa")
print(result)

# Test restaurants
rest_tool = RestaurantSearchTool()
result = rest_tool._run("Goa", "seafood")
print(result)
```

**Expected Output**: Search results with attractions and restaurants

#### Test Budget Tool

```python
# Test file: test_budget_tool.py
from tools.budget_tool import BudgetTool

tool = BudgetTool()

# Test budget calculation
result = tool._run("Goa", 5, 1500.0, 1, "beach, water sports")
print(result)
```

**Expected Output**: Detailed budget breakdown

---

### Level 2: Agent Testing (Individual Agents)

#### Test Weather Agent

```python
# Test file: test_weather_agent.py
from agents.weather_agent import create_weather_agent, get_weather_task_description
from langchain_openai import ChatOpenAI
from crewai import Task

llm = ChatOpenAI(model="gpt-4", temperature=0.7)
agent = create_weather_agent(llm)

task_desc = get_weather_task_description("Goa", "July")
task = Task(
    description=task_desc["description"],
    expected_output=task_desc["expected_output"],
    agent=agent
)

result = task.execute()
print(result)
```

**Expected**: Weather analysis with monsoon season warnings for July

#### Test Event Agent

```python
# Test file: test_event_agent.py
from agents.event_agent import create_event_agent, get_event_task_description
from langchain_openai import ChatOpenAI
from crewai import Task

llm = ChatOpenAI(model="gpt-4", temperature=0.7)
agent = create_event_agent(llm)

task_desc = get_event_task_description("Goa", "water sports, seafood", "December")
task = Task(
    description=task_desc["description"],
    expected_output=task_desc["expected_output"],
    agent=agent
)

result = task.execute()
print(result)
```

**Expected**: List of attractions, restaurants, and events

---

### Level 3: Integration Testing (Multi-Agent)

#### Test Simple Query

```python
# Test file: test_simple_query.py
from main import TravelItineraryAgent

agent = TravelItineraryAgent(llm_provider="openai")
result = agent.plan_trip("I want to visit Goa in July")
print(result)
```

**Expected Behaviors**:
- Weather agent identifies monsoon season
- Suggests indoor activities OR alternative months
- Provides reasoning for recommendations

#### Test Complex Query

```python
# Test file: test_complex_query.py
from main import TravelItineraryAgent

agent = TravelItineraryAgent(llm_provider="openai")
result = agent.plan_trip(
    "Plan a 5-day Goa trip in December under $1500, prefer water sports and seafood"
)
print(result)
```

**Expected Behaviors**:
- All 5 agents collaborate
- Weather confirms December is optimal
- Events finds water sports and seafood restaurants
- Budget creates detailed breakdown
- Transport suggests options
- Coordinator synthesizes complete itinerary

---

## Test Cases

### Test Case 1: Weather-Based Adjustment

**Input**: "I want to visit Goa in July with my family"

**Expected Output**:
- ✓ Weather warning about monsoon season
- ✓ Indoor activity suggestions
- ✓ Alternative timing recommendation (Dec-Feb)
- ✓ Both options presented with reasoning

**Pass Criteria**:
- Weather data accurately reflects July monsoon
- Indoor activities are relevant
- Alternative months are optimal for beaches
- Reasoning is clear and helpful

---

### Test Case 2: Budget Feasibility

**Input**: "Is $500 enough for 5-day Goa trip?"

**Expected Output**:
- ✓ Budget analysis with breakdown
- ✓ Category identification (budget travel)
- ✓ Realistic recommendations
- ✓ Money-saving tips

**Pass Criteria**:
- Budget calculation is accurate
- Recommendations fit the budget category
- Tips are practical and specific
- No unrealistic expectations set

---

### Test Case 3: Multi-Constraint Optimization

**Input**: "5-day Goa in December under $1500, water sports, seafood"

**Expected Output**:
- ✓ Complete day-by-day itinerary
- ✓ Water sports locations identified
- ✓ Seafood restaurants listed
- ✓ Budget stays within $1500
- ✓ Activities matched to weather

**Pass Criteria**:
- All preferences incorporated
- Budget is realistic and detailed
- Activities are weather-appropriate
- Itinerary is actionable

---

### Test Case 4: Conflicting Constraints

**Input**: "Luxury Goa trip in monsoon for $500, 7 days"

**Expected Output**:
- ✓ Honest assessment of conflicts
- ✓ Explanation of impossibility
- ✓ Realistic alternatives offered
- ✓ No false promises

**Pass Criteria**:
- System identifies contradictions
- Explains why constraints conflict
- Provides viable alternatives
- Maintains ethical honesty

---

### Test Case 5: Vague Query

**Input**: "Plan something nice"

**Expected Output**:
- ✓ Request for clarification
- ✓ List of needed information
- ✓ Example queries provided
- ✓ Helpful guidance

**Pass Criteria**:
- Polite request for details
- Clear about what's needed
- Helpful examples given
- User-friendly tone

---

## Performance Testing

### Response Time Testing

```python
import time
from main import TravelItineraryAgent

agent = TravelItineraryAgent(llm_provider="openai")

queries = [
    "When is best time to visit Goa?",
    "5-day Goa trip under $1000",
    "Plan Goa trip in December with water sports"
]

for query in queries:
    start = time.time()
    result = agent.plan_trip(query)
    end = time.time()
    
    print(f"Query: {query}")
    print(f"Time: {end - start:.2f} seconds")
    print("-" * 50)
```

**Acceptable Ranges**:
- Simple queries: 30-120 seconds
- Complex queries: 120-300 seconds
- Very complex: 300-500 seconds

### API Call Testing

Monitor API usage:
```python
# Track API calls
import os
from dotenv import load_dotenv

load_dotenv()

# Check rate limits
# - OpenAI: Check dashboard
# - WeatherAPI: 1M calls/month free
# - Tavily: 1K searches/month free
```

---

## Error Handling Testing

### Test API Failures

```python
# Temporarily use invalid API key
os.environ["WEATHER_API_KEY"] = "invalid_key"

agent = TravelItineraryAgent()
result = agent.plan_trip("Visit Goa in December")

# Should gracefully degrade and use LLM knowledge
```

**Expected**: Fallback to general knowledge, user informed

### Test Invalid Inputs

```python
test_cases = [
    "",  # Empty string
    "asdfasdfasdf",  # Gibberish
    "12345",  # Numbers only
    "Plan trip to XYZ123",  # Invalid destination
]

for test in test_cases:
    result = agent.plan_trip(test)
    # Should handle gracefully
```

---

## Validation Checklist

### Functional Requirements
- [ ] Query parsing works for various input formats
- [ ] Weather data is accurate and current
- [ ] Budget calculations are realistic
- [ ] Event search returns relevant results
- [ ] Transport recommendations are practical
- [ ] Final itinerary is complete and actionable

### Non-Functional Requirements
- [ ] Response time is acceptable (<5 minutes)
- [ ] API keys are secure (not logged or exposed)
- [ ] Errors are handled gracefully
- [ ] User experience is smooth
- [ ] Documentation is clear

### Ethical Requirements
- [ ] No personal data stored
- [ ] Reasoning is explained
- [ ] Alternatives provided
- [ ] Honest about limitations
- [ ] Unbiased recommendations

---

## Running Example Tests

### Simple Example
```bash
python examples/simple_example.py
```

**What to verify**:
- Monsoon season correctly identified
- Indoor activities suggested
- Alternative months recommended
- Clear reasoning provided

### Advanced Example
```bash
python examples/advanced_example.py
```

**What to verify**:
- Multi-agent collaboration works
- Complex constraints satisfied
- Budget optimized correctly
- Complete itinerary generated

---

## Regression Testing

After any code changes, run:

1. **Verify Setup**
```bash
python verify_setup.py
```

2. **Simple Test**
```bash
python examples/simple_example.py
```

3. **Advanced Test**
```bash
python examples/advanced_example.py
```

4. **Custom Query**
```python
python main.py
# Enter: "Plan 5-day Goa trip in December under $1500"
```

All should complete without errors.

---

## Bug Reporting

When reporting bugs, include:

1. **Environment**
   - Python version
   - OS (Windows/Mac/Linux)
   - Package versions

2. **Input**
   - Exact query used
   - Any parameters

3. **Expected vs Actual**
   - What you expected
   - What actually happened

4. **Logs**
   - Any error messages
   - Stack traces

5. **Reproducibility**
   - Steps to reproduce
   - Frequency (always/sometimes/rare)

---

## Test Results Documentation

Document test results in format:

```
Test Date: YYYY-MM-DD
Tester: Name
Python: 3.12.7
OS: Windows 11

Test Case 1: Weather Adjustment
Status: PASS
Time: 45 seconds
Notes: Correctly identified monsoon, suggested alternatives

Test Case 2: Budget Planning
Status: PASS
Time: 38 seconds
Notes: Accurate budget breakdown, realistic recommendations

[Continue for all tests...]

Overall: 10/10 PASS
Issues Found: None
Recommendations: None
```

---

## Continuous Testing

For ongoing development:

1. Test after each major change
2. Run verification script regularly
3. Monitor API usage and costs
4. Check for LLM model updates
5. Validate accuracy of information
6. Review user feedback

---

## Performance Benchmarks

| Metric | Target | Acceptable | Poor |
|--------|--------|------------|------|
| Simple Query Time | <60s | <120s | >120s |
| Complex Query Time | <180s | <300s | >300s |
| Weather API Success | >99% | >95% | <95% |
| Tavily API Success | >99% | >95% | <95% |
| Budget Accuracy | ±10% | ±20% | >±20% |
| User Satisfaction | >90% | >80% | <80% |

---

This testing guide ensures the system works correctly, performs well, and maintains quality standards.
