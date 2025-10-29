# Quick Start Guide - Travel Itinerary Design Agent

## 🚀 Get Started in 5 Minutes

This guide will help you set up and run the Travel Itinerary Design Agent quickly.

---

## Prerequisites

- **Python 3.12.7** (or Python 3.10+)
- **API Keys** (free tiers available):
  - OpenAI or Anthropic API key
  - WeatherAPI key
  - Tavily API key

---

## Step 1: Get Your API Keys

### OpenAI API Key (Option 1)
1. Visit [platform.openai.com/signup](https://platform.openai.com/signup)
2. Create an account
3. Go to [API Keys](https://platform.openai.com/api-keys)
4. Click "Create new secret key"
5. Copy and save the key securely

**Pricing**: Pay-as-you-go, ~$0.10-0.50 per itinerary

### Anthropic API Key (Option 2)
1. Visit [console.anthropic.com](https://console.anthropic.com)
2. Create an account
3. Navigate to API Keys section
4. Generate a new API key
5. Copy and save the key

**Pricing**: Pay-as-you-go, similar to OpenAI

### WeatherAPI Key (Required)
1. Visit [weatherapi.com/signup.aspx](https://www.weatherapi.com/signup.aspx)
2. Sign up for a FREE account
3. Find your API key in the dashboard
4. Copy the key

**Free Tier**: 1,000,000 calls/month (more than enough!)

### Tavily API Key (Required)
1. Visit [tavily.com](https://tavily.com)
2. Sign up for an account
3. Get your API key from dashboard
4. Copy the key

**Free Tier**: 1,000 searches/month

---

## Step 2: Installation

### Clone or Download

```bash
# If using Git
git clone <repository-url>
cd travel_agent

# Or download and extract the ZIP file
```

### Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- CrewAI (multi-agent framework) - version 0.80.0
- CrewAI Tools - version 0.12.0
- LangChain (LLM integration)
- OpenAI and Anthropic clients
- Required utilities

**Note**: We use specific compatible versions to avoid dependency conflicts with chromadb.

---

## Step 3: Configure API Keys

### Create .env File

```bash
# Copy the example file
cp .env.example .env

# Windows (if cp doesn't work)
copy .env.example .env
```

### Edit .env File

Open `.env` in any text editor and add your API keys:

```env
# Choose ONE LLM provider (or add both for flexibility)

# Option 1: OpenAI
OPENAI_API_KEY=sk-your-openai-key-here

# Option 2: Anthropic
ANTHROPIC_API_KEY=sk-ant-your-anthropic-key-here

# Required APIs
WEATHER_API_KEY=your-weatherapi-key-here
TAVILY_API_KEY=tvly-your-tavily-key-here
```

**Important**: Never commit the `.env` file to version control!

---

## Step 4: Run the Application

### Interactive Mode

```bash
python main.py
```

You'll see:
```
======================================================================
🌴 Welcome to AI Travel Itinerary Planner 🌴
======================================================================

This intelligent system uses multiple AI agents to plan your perfect trip!

Example queries:
  • "Plan a 5-day trip to Goa in December under $2000"
  • "I want to visit Goa in July with my family"
  ...

📝 Enter your travel query (or 'quit' to exit):
```

### Try Your First Query

```
📝 Enter your travel query: Plan a 5-day Goa trip in December under $1500
```

The system will:
1. Parse your query
2. Activate specialized agents
3. Gather weather, events, budget, transport info
4. Generate a complete itinerary
5. Display the results

**Processing time**: 2-5 minutes (agents working in parallel)

---

## Step 5: Example Queries

### Simple Queries

```
"When is the best time to visit Goa?"
"Is $1000 enough for a 5-day Goa trip?"
"I want to visit Goa in July with my family"
```

### Detailed Queries

```
"Plan a 5-day Goa trip in December under $2000, prefer water sports"
"Budget-friendly Goa trip for 3 people in February"
"Romantic Goa getaway, 4 days, quiet beaches, fine dining"
"7-day adventure trip to Goa in January under $1200"
```

---

## Understanding the Output

### Output Structure

```
# Travel Itinerary: Goa

## Executive Summary
[Overall assessment, weather analysis, key highlights]

## Day-by-Day Itinerary
### Day 1: [Theme]
- Morning: [Activity + cost]
- Lunch: [Restaurant]
- Afternoon: [Activity + cost]
- Dinner: [Restaurant]
- Daily Budget: $X

[Continue for all days...]

## Budget Summary
[Detailed breakdown, comparison to target]

## Logistics Guide
[Transportation, accommodation, practical tips]

## Tips & Recommendations
[Packing, safety, local insights]

## Alternative Plans
[Bad weather options, different timing]
```

### Saving Your Itinerary

After generation, you'll be asked:
```
💾 Would you like to save this itinerary? (y/n):
```

Type `y` to save to a file like `itinerary_20251029_143022.txt`

---

## Troubleshooting

### Common Issues

#### Issue 1: "OPENAI_API_KEY not found"
**Solution**: 
- Verify `.env` file exists in the project root
- Check API key is correctly formatted
- Ensure no extra spaces or quotes
- Restart the application

#### Issue 2: "Weather API error"
**Solution**:
- Verify WeatherAPI key is correct
- Check internet connection
- Ensure you haven't exceeded free tier limits
- Wait a minute and try again

#### Issue 3: "Import Error: No module named 'crewai'"
**Solution**:
```bash
# Ensure virtual environment is activated
# Then reinstall dependencies
pip install -r requirements.txt
```

#### Issue 4: Slow Response
**Solution**:
- First run is slower (model loading)
- Complex queries take 3-5 minutes (normal)
- Check internet connection
- Reduce query complexity

#### Issue 5: "Rate limit exceeded"
**Solution**:
- Wait a few minutes
- Check your API usage dashboard
- Consider upgrading API plan if needed

---

## Running Examples

### Simple Use Case Example

```bash
python examples/simple_example.py
```

Demonstrates weather-based adjustments (monsoon season handling)

### Advanced Use Case Example

```bash
python examples/advanced_example.py
```

Demonstrates multi-agent collaboration with complex constraints

---

## Tips for Best Results

### 1. Be Specific
❌ "Plan a trip"
✅ "Plan a 5-day beach trip to Goa in December under $1500"

### 2. Include Key Details
- Destination
- Duration (number of days)
- Budget (approximate)
- Timing (month or dates)
- Preferences (optional)

### 3. Natural Language Works
You don't need perfect formatting. The system understands:
- "I want to visit Goa next December"
- "Beach vacation in Goa, maybe 5 days, around $1000"
- "Family trip to Goa during Christmas"

### 4. Ask Follow-up Questions
The system can handle:
- "Is July a good time to visit Goa?"
- "What's the best month for water sports?"
- "How much should I budget for 3 people?"

---

## Next Steps

### Learn More
- Read [ARCHITECTURE.md](../ARCHITECTURE.md) for system design
- Check [USE_CASES.md](docs/USE_CASES.md) for more examples
- Review [PEAS_FRAMEWORK.md](docs/PEAS_FRAMEWORK.md) for technical details
- Read [ETHICS.md](docs/ETHICS.md) for ethical considerations

### Customize
- Modify agent prompts in `agents/` directory
- Add new tools in `tools/` directory
- Adjust budget templates in `tools/budget_tool.py`
- Change LLM provider in `main.py`

### Contribute
- Report bugs via GitHub issues
- Suggest features
- Submit pull requests
- Share your itineraries

---

## Cost Estimates

### API Costs (Approximate)

**Per Itinerary**:
- OpenAI GPT-4: $0.30 - $0.80
- Anthropic Claude: $0.20 - $0.60
- WeatherAPI: Free (within limits)
- Tavily: Free (within limits)

**Monthly** (20 itineraries):
- Total: $6 - $16

**Note**: Use GPT-3.5-turbo for lower costs ($0.05-0.15 per itinerary)

---

## Getting Help

### Resources
- 📖 Documentation in `docs/` folder
- 💬 GitHub Issues for bug reports
- 📧 Community discussions

### Common Questions

**Q: Can I use GPT-3.5 instead of GPT-4?**
A: Yes! Edit `main.py` line with `llm_provider` or set `DEFAULT_MODEL=gpt-3.5-turbo` in `.env`

**Q: Can I add other destinations?**
A: Yes! The system works for any destination, not just Goa.

**Q: How accurate are cost estimates?**
A: Within ±15% typically. Always verify before booking.

**Q: Can I use this offline?**
A: No, it requires internet for API calls.

**Q: Is my data stored?**
A: No personal data is stored. Only saved if you explicitly request it.

---

## Success!

You're now ready to plan amazing trips with AI! 🎉

Try your first query and experience intelligent travel planning!

```bash
python main.py
```

Happy travels! 🌍✈️🏖️
