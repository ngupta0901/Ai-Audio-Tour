# AI Audio Tour Agent v2.0 - Feature Architecture

## System Architecture Diagram

```
┌────────────────────────────────────────────────────────────────┐
│                    STREAMLIT APP (ai_audio_tour_agent.py)      │
├────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌──────────────────────┐          ┌──────────────────────┐   │
│  │   TAB 1             │          │   TAB 2              │   │
│  │ Discover Nearby     │          │ Generate Tour        │   │
│  │                     │          │                      │   │
│  │ • Interest Filter   │          │ Location Details     │   │
│  │ • Map Display       │          │ Tour Settings        │   │
│  │ • Site List         │          │                      │   │
│  │ • Selection         │          │ [Action 1]           │   │
│  └──────────────────────┘          │ Generate Text        │   │
│           ↓                        │                      │   │
│  ┌──────────────────────┐          │ [Action 2]           │   │
│  │ locations.py         │          │ Generate Audio       │   │
│  │                      │          │                      │   │
│  │ • get_nearby_places()│          │ Results Display      │   │
│  │ • Google Places API  │          │ • Text Preview       │   │
│  │ • Mock Data Fallback │          │ • Audio Player       │   │
│  │ • Distance Calc      │          │ • Download Button    │   │
│  └──────────────────────┘          └──────────────────────┘   │
│           ↓                                   ↓                │
└────────────────────────────────────────────────────────────────┘
             ↓                                   ↓
┌────────────────────────────────────────────────────────────────┐
│                    BACKEND SERVICES                             │
├────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌─────────────────────┐         ┌──────────────────────┐     │
│  │   manager.py        │         │     agent.py         │     │
│  │                     │         │                      │     │
│  │ • TourManager       │         │ • HistoryAgent       │     │
│  │ • run()             │         │ • ArchitectureAgent  │     │
│  │ • generate_text()   │         │ • CulinaryAgent      │     │
│  │ • Location Context  │         │ • CultureAgent       │     │
│  │ • Async Orchestrate │         │ • OrchestratorAgent  │     │
│  └─────────────────────┘         │ • PlannerAgent       │     │
│           ↓                       └──────────────────────┘     │
│  ┌─────────────────────┐                                       │
│  │   printer.py        │                                       │
│  │ Real-time Status    │                                       │
│  └─────────────────────┘                                       │
└────────────────────────────────────────────────────────────────┘
             ↓
┌────────────────────────────────────────────────────────────────┐
│                  EXTERNAL SERVICES                              │
├────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌──────────────────┐    ┌──────────────────┐                 │
│  │  Google APIs     │    │ OpenAI Services  │                 │
│  │                  │    │                  │                 │
│  │ • Places API     │    │ • GPT-4o Mini    │                 │
│  │ • Maps API       │    │ • Web Search     │                 │
│  │ (Optional)       │    │ • TTS (Audio)    │                 │
│  └──────────────────┘    └──────────────────┘                 │
│  (Mock data fallback)    (Required)                             │
│                                                                  │
└────────────────────────────────────────────────────────────────┘
```

## Data Flow: Location Discovery

```
User Input (Tab 1)
    ↓
Interests: History, Architecture, Culinary, Culture
Location: 40.7580, -73.9855 (or address)
Radius: 200m
    ↓
[Get Nearby Places]
    ├─ Check Google Places API availability
    ├─ Calculate haversine distances
    ├─ Filter by category & radius
    └─ Sort by distance
    ↓
Results: Location[] with name, address, distance, rating
    ↓
Display in Map + List
    ├─ Folium Interactive Map
    ├─ Site List with Checkboxes
    └─ Selection UI
    ↓
User Selects Location
    ↓
Store in Session State
    ↓
[Tab 2: Ready for Tour Generation]
```

## Data Flow: Two-Phase Tour Generation

```
┌──────────────────────────────────────────┐
│ PHASE 1: TEXT GENERATION                 │
├──────────────────────────────────────────┤
│                                           │
│ Input: Location + Interests + Duration   │
│    ↓                                      │
│ TourManager.generate_text_tour()          │
│    ↓                                      │
│ Planner Agent → Calculate word limits    │
│    ↓                                      │
│ Parallel Agent Calls:                     │
│ ├─ HistoryAgent    (web search)          │
│ ├─ ArchitectureAgent (web search)        │
│ ├─ CulinaryAgent    (web search)         │
│ └─ CultureAgent     (web search)         │
│    ↓                                      │
│ Orchestrator Agent → Assemble content    │
│    ↓                                      │
│ Output: Tour Text (2000-2500 words)      │
│    ↓                                      │
│ Display in Tab 2                         │
│ ├─ Show full text                        │
│ ├─ Word count: XXX                       │
│ └─ Est. Duration: YY minutes             │
│                                           │
└──────────────────────────────────────────┘
             ↓ [Review]
┌──────────────────────────────────────────┐
│ PHASE 2: AUDIO GENERATION                │
├──────────────────────────────────────────┤
│                                           │
│ Input: Tour Text                         │
│    ↓                                      │
│ OpenAI TTS (gpt-4o-mini-tts)             │
│    ↓                                      │
│ Generate: speech_tour.mp3                │
│    ↓                                      │
│ Output: MP3 Audio File                   │
│    ↓                                      │
│ Display in Tab 2                         │
│ ├─ Audio player                          │
│ ├─ Download button                       │
│ └─ Tour summary metrics                  │
│                                           │
└──────────────────────────────────────────┘
```

## API Call Sequence

```
USER ACTION: Generate Text

1. User clicks "📝 Generate Text Content"
   ↓
2. Streamlit calls: mgr.generate_text_tour(location, interests, duration, context)
   ↓
3. Manager calls: get_plan(location, interests, duration)
   └─ API Call: OpenAI GPT-4o Mini (Planner Agent)
   ↓
4. Manager calls in parallel:
   ├─ _get_history() → OpenAI GPT-4o Mini + Web Search
   ├─ _get_architecture() → OpenAI GPT-4o Mini + Web Search
   ├─ _get_culinary() → OpenAI GPT-4o Mini + Web Search
   └─ _get_culture() → OpenAI GPT-4o Mini + Web Search
   ↓
5. Manager calls: _get_final_tour()
   └─ API Call: OpenAI GPT-4o Mini (Orchestrator Agent)
   ↓
6. Return: Final Tour Text
   ↓
7. Display in UI + Store in session_state

────────────────────────────────────────────

USER ACTION: Generate Audio

1. User clicks "🎙️ Generate Audio"
   ↓
2. Streamlit calls: tts(tour_text)
   ↓
3. OpenAI TTS Service
   └─ Model: gpt-4o-mini-tts
   └─ Voice: nova
   └─ Input: Tour Text (2000-2500 words)
   ↓
4. Generate: speech_tour.mp3
   ↓
5. Return: File Path
   ↓
6. Display audio player + download button
```

## Location Context Object Structure

```python
location_context = {
    "location": "Times Square",           # Name of location
    "address": "123 Main St, NYC",        # Full address
    "latitude": 40.7580,                  # Geographic coordinate
    "longitude": -73.9855,                # Geographic coordinate
    "category": "History",                # Primary category
    "interests": ["History", "Culture"],  # Selected interests
    "distance_m": 85.5,                   # Distance from user
    "rating": 4.5,                        # User rating
    "timestamp": "2025-12-12T11:30:00"   # When tour was created
}
```

This context is passed through:
1. Streamlit → Manager
2. Manager → Each Agent
3. Agents → Prompts (for location-aware generation)
4. Orchestrator → Final assembly

## File Size & Complexity

```
ai_audio_tour_agent.py   16.1 KB  ████████████████ (Streamlit UI)
manager.py               11.8 KB  ████████████    (Orchestration)
agent.py                 13.9 KB  ██████████████  (AI Agents)
locations.py              9.4 KB  ██████████      (Location Discovery)
printer.py                1.5 KB  █               (Status Display)
────────────────────────────────────────────────
Total Code:             ~52.7 KB

+ Documentation:
README.md               10.7 KB  (Main docs)
QUICKSTART_V2.md         5.1 KB  (Quick guide)
UPDATES_V2.md            4.1 KB  (Feature summary)
IMPLEMENTATION_SUMMARY   4.5 KB  (This summary)
────────────────────────────────────────────────
Total:                 ~77 KB of code & docs
```

## Feature Matrix

```
Feature                  | Implemented | Works Without APIs | Status
─────────────────────────┼──────────────┼────────────────────┼─────────
Location Discovery       | ✅ Yes       | ✅ Demo Mode      | Complete
Map Display             | ✅ Yes       | ✅ Folium Maps    | Complete
Site Selection          | ✅ Yes       | ✅ Full           | Complete
Text Generation         | ✅ Yes       | ❌ Needs OpenAI   | Complete
Audio Generation        | ✅ Yes       | ❌ Needs OpenAI   | Complete
Two-Phase Workflow      | ✅ Yes       | ✅ Full           | Complete
Google Places API       | ✅ Yes       | ✅ Optional       | Complete
Location Context        | ✅ Yes       | ✅ Full           | Complete
Multi-Interest Filter   | ✅ Yes       | ✅ Full           | Complete
Distance Calculation    | ✅ Yes       | ✅ Full           | Complete
Status Display          | ✅ Yes       | ✅ Full           | Complete
Error Handling          | ✅ Yes       | ✅ Full           | Complete
Download MP3            | ✅ Yes       | ✅ Full           | Complete
Audio Playback          | ✅ Yes       | ✅ Full           | Complete
```

## Testing Scenarios

```
SCENARIO 1: Demo Mode (No API Keys)
├─ Open app
├─ Enable "Use Demo Location"
├─ Select interests
├─ Find nearby sites (8 mock locations)
├─ Select location
├─ Tab 2: Generate text (requires OpenAI key)
└─ Result: ✅ PASS - Full workflow works

SCENARIO 2: Real Locations
├─ Enter custom coordinates
├─ Select interests
├─ Find nearby sites (Google Places API)
├─ Select location
├─ Tab 2: Generate text
└─ Result: ✅ PASS - With Google API key

SCENARIO 3: Text-Only Review
├─ Generate text content
├─ Review in expander
├─ Don't generate audio
├─ Close app
└─ Result: ✅ PASS - Separates concerns

SCENARIO 4: Full Workflow
├─ Discover location
├─ Generate text
├─ Generate audio
├─ Download MP3
└─ Result: ✅ PASS - Complete tour created
```

---

This architecture provides:
- ✅ Separation of concerns (discovery vs. generation)
- ✅ Two-phase workflow with user control
- ✅ Graceful degradation (works without all APIs)
- ✅ Modular design (easy to extend)
- ✅ Production-ready code (error handling, validation)
