# System Diagrams - Travel Itinerary Design Agent

This document contains visual representations of the system architecture, data flow, and agent interactions.

---

## 1. High-Level System Architecture

```
┌───────────────────────────────────────────────────────────────────┐
│                         USER INTERFACE                            │
│                  (Natural Language Queries)                       │
└─────────────────────────────┬─────────────────────────────────────┘
                              │
                              ▼
┌───────────────────────────────────────────────────────────────────┐
│                       MAIN APPLICATION                            │
│                         (main.py)                                 │
│  • Query Parser                                                   │
│  • Parameter Extractor                                            │
│  • Crew Orchestrator                                              │
└─────────────────────────────┬─────────────────────────────────────┘
                              │
                              ▼
┌───────────────────────────────────────────────────────────────────┐
│                    CREWAI FRAMEWORK LAYER                         │
│                                                                   │
│  ┌─────────────────────────────────────────────────────────┐    │
│  │         COORDINATOR AGENT (Manager Role)                │    │
│  │  • Orchestrates all agents                              │    │
│  │  • Synthesizes information                              │    │
│  │  • Generates final itinerary                            │    │
│  └──────────┬────────────┬────────────┬────────────┬───────┘    │
│             │            │            │            │             │
│    ┌────────▼──────┐┌────▼─────┐┌────▼─────┐┌────▼──────┐      │
│    │   Weather     ││  Event   ││  Budget  ││ Transport │      │
│    │    Agent      ││  Agent   ││  Agent   ││   Agent   │      │
│    └────────┬──────┘└────┬─────┘└────┬─────┘└────┬──────┘      │
└─────────────┼─────────────┼───────────┼───────────┼─────────────┘
              │             │           │           │
              ▼             ▼           ▼           ▼
┌───────────────────────────────────────────────────────────────────┐
│                         TOOL LAYER                                │
│  ┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐  │
│  │ Weather  │    │  Tavily  │    │  Budget  │    │ Transport│  │
│  │   Tool   │    │   Tool   │    │   Tool   │    │Analysis  │  │
│  └────┬─────┘    └────┬─────┘    └────┬─────┘    └────┬─────┘  │
└───────┼───────────────┼─────────────────┼──────────────┼─────────┘
        │               │                 │              │
        ▼               ▼                 ▼              ▼
┌───────────────────────────────────────────────────────────────────┐
│                    EXTERNAL SERVICES                              │
│  ┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐  │
│  │ Weather  │    │  Tavily  │    │   LLM    │    │ Internal │  │
│  │   API    │    │ Web API  │    │(GPT-4 or │    │Knowledge │  │
│  │          │    │          │    │ Claude)  │    │   Base   │  │
│  └──────────┘    └──────────┘    └──────────┘    └──────────┘  │
└───────────────────────────────────────────────────────────────────┘
```

---

## 2. Agent Interaction Flow (Sequential Tasks)

```
┌─────────────────────────────────────────────────────────────────┐
│ User Query: "Plan 5-day Goa trip in December under $1500"      │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
                ┌────────────────┐
                │  COORDINATOR   │
                │     AGENT      │
                └────────┬───────┘
                         │
        ┌────────────────┼────────────────┬────────────────┐
        │                │                │                │
        ▼                ▼                ▼                ▼
   ┌─────────┐      ┌─────────┐     ┌─────────┐     ┌─────────┐
   │ TASK 1  │      │ TASK 2  │     │ TASK 3  │     │ TASK 4  │
   │ Weather │      │  Event  │     │ Budget  │     │Transport│
   │ Analysis│      │ Search  │     │Planning │     │Planning │
   └────┬────┘      └────┬────┘     └────┬────┘     └────┬────┘
        │                │                │                │
        │    ┌───────────┘                │                │
        │    │            ┌───────────────┘                │
        │    │            │                ┌───────────────┘
        ▼    ▼            ▼                ▼
   ┌────────────────────────────────────────────┐
   │       Weather        │      Event          │
   │       Output         │      Output         │
   ├──────────────────────┼─────────────────────┤
   │  • December: 25-32°C │  • Water sports at  │
   │  • Perfect conditions│    Baga Beach       │
   │  • No rain expected  │  • Seafood at       │
   │                      │    Fisherman's      │
   └──────────┬───────────┴─────────────────────┘
              │
              │  Context Shared
              │
              ▼
   ┌──────────────────────────────────────────────┐
   │       Budget         │     Transport         │
   │       Output         │      Output           │
   ├──────────────────────┼───────────────────────┤
   │  • $1500 budget OK   │  • Flight: $150       │
   │  • $300/day mid-lux  │  • Scooter: $15/day   │
   │  • Remaining: $150   │  • Total: $225        │
   └──────────┬───────────┴───────────────────────┘
              │
              │  All Context
              │
              ▼
        ┌─────────────┐
        │   TASK 5    │
        │COORDINATOR  │
        │  SYNTHESIS  │
        └──────┬──────┘
               │
               ▼
   ┌─────────────────────────────────────────────┐
   │     COMPLETE ITINERARY                      │
   │  • Executive Summary                        │
   │  • Day-by-Day Plan (5 days)                 │
   │  • Budget Breakdown                         │
   │  • Logistics Guide                          │
   │  • Tips & Recommendations                   │
   └─────────────────────────────────────────────┘
```

---

## 3. Data Flow Diagram

```
┌───────────────────────────────────────────────────────────────┐
│                    INPUT PROCESSING                           │
└───────────────────────────────┬───────────────────────────────┘
                                │
                Natural Language Query
                                │
                                ▼
                    ┌─────────────────────┐
                    │   Query Parser      │
                    │  • Extract dest.    │
                    │  • Extract duration │
                    │  • Extract budget   │
                    │  • Extract prefs    │
                    └──────────┬──────────┘
                               │
                    Structured Parameters
                               │
┌──────────────────────────────┼──────────────────────────────┐
│                              │                              │
│                         AGENT LAYER                         │
│                              │                              │
│                              ▼                              │
│           ┌──────────────────────────────────┐             │
│           │    Weather Agent Processing      │             │
│           ├──────────────────────────────────┤             │
│           │ Input: Location + Dates          │             │
│           │ Tool: WeatherAPI                 │             │
│           │ Output: Weather + Recommendations│             │
│           └────────────┬─────────────────────┘             │
│                        │                                    │
│                Weather Data                                 │
│                        │                                    │
│                        ▼                                    │
│           ┌──────────────────────────────────┐             │
│           │     Event Agent Processing       │             │
│           ├──────────────────────────────────┤             │
│           │ Input: Location + Prefs + Weather│             │
│           │ Tool: Tavily Search              │             │
│           │ Output: Attractions + Events     │             │
│           └────────────┬─────────────────────┘             │
│                        │                                    │
│              Event & Attraction Data                        │
│                        │                                    │
│                        ▼                                    │
│           ┌──────────────────────────────────┐             │
│           │    Budget Agent Processing       │             │
│           ├──────────────────────────────────┤             │
│           │ Input: Duration + Budget + Prefs │             │
│           │ Tool: Budget Calculator          │             │
│           │ Output: Cost Breakdown + Tips    │             │
│           └────────────┬─────────────────────┘             │
│                        │                                    │
│                   Budget Data                               │
│                        │                                    │
│                        ▼                                    │
│           ┌──────────────────────────────────┐             │
│           │   Transport Agent Processing     │             │
│           ├──────────────────────────────────┤             │
│           │ Input: Origin + Dest + Budget    │             │
│           │ Tool: Tavily + Internal Logic    │             │
│           │ Output: Transport Options        │             │
│           └────────────┬─────────────────────┘             │
│                        │                                    │
│                 Transport Data                              │
│                        │                                    │
└────────────────────────┼─────────────────────────────────┘
                         │
         All Agent Outputs (Combined Context)
                         │
                         ▼
          ┌──────────────────────────────────┐
          │  Coordinator Synthesis           │
          ├──────────────────────────────────┤
          │ • Cross-validate information     │
          │ • Resolve conflicts              │
          │ • Optimize scheduling            │
          │ • Generate narrative             │
          │ • Create day-by-day plan         │
          └────────────┬─────────────────────┘
                       │
            Final Itinerary Document
                       │
                       ▼
┌───────────────────────────────────────────────────────────────┐
│                    OUTPUT GENERATION                          │
│  • Formatted itinerary                                        │
│  • Budget summary                                             │
│  • Practical tips                                             │
│  • Alternative plans                                          │
└───────────────────────────────────────────────────────────────┘
```

---

## 4. Agent Communication Protocol (CrewAI)

```
┌─────────────────────────────────────────────────────────┐
│                  CrewAI Task System                     │
└─────────────────────────────────────────────────────────┘

Task 1: Weather Analysis
┌───────────────────────────────────────┐
│ description: "Analyze weather for..." │
│ agent: weather_agent                  │
│ context: []                           │
│ expected_output: "Weather report"     │
└─────────────────┬─────────────────────┘
                  │
            Executes
                  │
                  ▼
            ┌──────────┐
            │ Output 1 │
            │ Weather  │
            │  Report  │
            └─────┬────┘
                  │
         Passed as context
                  │
                  ▼
Task 2: Event Search
┌───────────────────────────────────────┐
│ description: "Find attractions..."    │
│ agent: event_agent                    │
│ context: [Task 1]  ← Uses weather    │
│ expected_output: "Event list"         │
└─────────────────┬─────────────────────┘
                  │
            Executes
                  │
                  ▼
            ┌──────────┐
            │ Output 2 │
            │  Event   │
            │   List   │
            └─────┬────┘
                  │
         Both outputs passed
                  │
                  ▼
Task 3 & 4: Budget & Transport (Parallel)
┌──────────────────────┐  ┌──────────────────────┐
│ Budget Analysis      │  │ Transport Planning   │
│ context: [T1, T2]    │  │ context: [T1, T2]    │
└──────────┬───────────┘  └──────────┬───────────┘
           │                         │
     ┌─────▼─────┐             ┌─────▼─────┐
     │ Output 3  │             │ Output 4  │
     │  Budget   │             │ Transport │
     └─────┬─────┘             └─────┬─────┘
           │                         │
           └──────────┬──────────────┘
                      │
              All outputs combined
                      │
                      ▼
Task 5: Final Synthesis
┌───────────────────────────────────────┐
│ description: "Create itinerary..."    │
│ agent: coordinator                    │
│ context: [T1, T2, T3, T4] ← All data │
│ expected_output: "Complete plan"      │
└─────────────────┬─────────────────────┘
                  │
                  ▼
            ┌──────────┐
            │ Output 5 │
            │ Complete │
            │Itinerary │
            └──────────┘
```

---

## 5. Decision Tree Example (Monsoon Season)

```
                    User Query: "Visit Goa in July"
                              │
                              ▼
                    ┌──────────────────┐
                    │  Weather Agent   │
                    │  Analyzes July   │
                    └────────┬─────────┘
                             │
                    July = Monsoon Season?
                             │
                    ┌────────┴────────┐
                    │                 │
                   YES               NO
                    │                 │
                    ▼                 ▼
        ┌─────────────────────┐   Proceed with
        │ Heavy Rainfall      │   beach activities
        │ 85%+ Humidity       │
        │ Poor Beach Cond.    │
        └──────────┬──────────┘
                   │
          Agent Decision Point
                   │
      ┌────────────┼────────────┐
      │                         │
      ▼                         ▼
┌──────────────┐         ┌──────────────┐
│ Option A:    │         │ Option B:    │
│ Adapt Plan   │         │ Suggest      │
│              │         │ Alternative  │
└──────┬───────┘         └──────┬───────┘
       │                        │
       ▼                        ▼
┌──────────────┐         ┌──────────────┐
│ Indoor       │         │ Recommend    │
│ Activities:  │         │ December-    │
│ • Museums    │         │ February     │
│ • Spice      │         │ instead      │
│   Tours      │         │              │
│ • Heritage   │         │ Explain:     │
│   Sites      │         │ • Better     │
│ • Cooking    │         │   weather    │
│   Classes    │         │ • Beach      │
│              │         │   activities │
└──────────────┘         └──────────────┘
       │                        │
       └────────┬───────────────┘
                │
                ▼
      ┌──────────────────┐
      │ Present Both     │
      │ Options to User  │
      │ with Reasoning   │
      └──────────────────┘
```

---

## 6. Budget Optimization Flow

```
Input: Budget = $1500, Duration = 5 days, Location = Goa
                       │
                       ▼
              Calculate Daily Budget
                $1500 / 5 = $300/day
                       │
                       ▼
              Determine Category
              ($300/day = Mid-Luxury)
                       │
          ┌────────────┼────────────┐
          │            │            │
          ▼            ▼            ▼
     Budget       Mid-Range      Luxury
   (<$50/day)   ($50-$150/day) (>$150/day)
          │            │            │
          └────────────┼────────────┘
                       │
                       ▼
              Apply Cost Templates
              ┌─────────────────┐
              │ Accommodation:  │ 35% → $525
              │ Food:          │ 25% → $375
              │ Activities:    │ 25% → $375
              │ Transport:     │ 10% → $150
              │ Miscellaneous: │  5% → $ 75
              └────────┬────────┘
                       │
                       ▼
              Total: $1500 ✓
                       │
                       ▼
        ┌──────────────────────────┐
        │ Generate Recommendations │
        │ • Hotels: $80-100/night  │
        │ • Food: Mix local/tourist│
        │ • Rent scooter: $15/day  │
        │ • 4-5 major activities   │
        └──────────────────────────┘
```

---

## 7. Error Handling & Fallback System

```
                    API Call Initiated
                           │
                           ▼
                    Try API Request
                           │
              ┌────────────┴────────────┐
              │                         │
           SUCCESS                    FAILURE
              │                         │
              ▼                         ▼
      Return API Data           Check Error Type
              │                         │
              │          ┌──────────────┼──────────────┐
              │          │              │              │
              │      Timeout      Network Error   Auth Error
              │          │              │              │
              │          ▼              ▼              ▼
              │    ┌─────────┐    ┌─────────┐   ┌─────────┐
              │    │ Retry   │    │ Retry   │   │ Report  │
              │    │ Once    │    │ Once    │   │ to User │
              │    └────┬────┘    └────┬────┘   └────┬────┘
              │         │              │             │
              │         ▼              ▼             │
              │    Still Failed?  Still Failed?     │
              │         │              │             │
              │         └──────┬───────┘             │
              │                │                     │
              │                ▼                     │
              │        Use Fallback Strategy        │
              │                │                     │
              │        ┌───────┼───────┐            │
              │        │               │            │
              │        ▼               ▼            │
              │  ┌──────────┐   ┌──────────┐       │
              │  │ Use      │   │ Use LLM  │       │
              │  │ Cached   │   │ General  │       │
              │  │ Data     │   │Knowledge │       │
              │  └────┬─────┘   └────┬─────┘       │
              │       │              │             │
              │       └──────┬───────┘             │
              │              │                     │
              └──────────────┼─────────────────────┘
                             │
                             ▼
                      Return Result
                   (with disclaimer if
                    fallback was used)
```

---

These diagrams provide visual representations of the system's architecture, data flow, agent interactions, and key processes.
