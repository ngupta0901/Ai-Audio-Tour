# 🎧 AI Audio Tour Agent

A conversational voice agent system that generates immersive, self-guided audio tours based on user location, areas of interest, and preferred tour duration. Built on OpenAI's Agents SDK with real-time web search integration and expressive text-to-speech for natural, engaging audio content.

---

## 🌟 Overview

The AI Audio Tour Agent orchestrates a sophisticated multi-agent system to deliver personalized, location-specific audio tours. Each specialized agent contributes unique expertise—from historical narratives to architectural insights, cultural exploration, and culinary recommendations—creating a comprehensive, engaging experience tailored to user preferences and **geographic context**.

**Key Differentiator**: All content is deeply location-aware. Users specify their destination, and the system generates tours with location-specific details, landmark references, navigational context, and place-based recommendations.

---

## 🚀 Key Features

### 📍 Location-Based Discovery (v2.0)

- **Find Nearby Sites**: Automatically discover culturally significant locations within 200m of your current position
- **Preference-Based Filtering**: Filter nearby sites by interest categories (History, Architecture, Culinary, Culture)
- **Interactive Map Display**: Visual map with markers for your location and nearby points of interest
- **Customizable Search Radius**: Adjust search distance from 50m to 500m
- **Live Location Detection**: Use browser geolocation to automatically detect your position

### 🎙️ Multi-Agent Architecture

The system uses a team of specialized agents, each with distinct expertise and voice characteristics:

- **Orchestrator Agent**  
  Coordinates the overall tour flow, manages seamless transitions between sections, and assembles a cohesive narrative from all expert agents.

- **History Agent**  
  Delivers authoritative, insightful historical narratives that bring locations to life with contextual depth.

- **Architecture Agent**  
  Highlights architectural styles, design elements, and structural significance using a descriptive, technical approach.

- **Culture Agent**  
  Explores local customs, traditions, and artistic heritage with enthusiasm and cultural sensitivity.

- **Culinary Agent**  
  Describes local food specialties, dining traditions, and culinary significance in a passionate, appetizing tone.

- **Planner Agent**  
  Calculates optimal content allocation across agents based on user interests and selected tour duration.

---

### 📍 Location-Aware, Interest-Driven Content

- **Precise Location Input**: Users specify their destination (city, landmark, neighborhood, address)
- **Location-Centric Agents**: All specialist agents focus exclusively on the provided location
- **Geographic Context**: Tours include street names, district references, and landmark-specific information
- **Navigational Guidance**: Content provides practical direction cues ("as we walk through," "look to your left," etc.)
- **Location-Based Recommendations**: Restaurants, cultural venues, and attractions are specific to the entered location
- **Real-Time Web Search**: Current, location-verified information ensures up-to-date tours
- **Dynamic Content Weighting**: Content allocations adjust based on user interests for the specific location

---

### 🎧 Two-Phase Tour Generation

The app now splits tour creation into two distinct actions:

1. **Text Generation Phase**: Create the written tour content tailored to your selected location and interests
2. **Audio Synthesis Phase**: Convert the tour text to natural-sounding speech (with full control over when to generate audio)

This separation allows you to:
- Review and edit tour content before audio generation
- Generate audio only when satisfied with the text
- Manage API costs by controlling when expensive TTS operations occur

---

- **Multiple Duration Options**: Choose from 15, 30, or 60-minute tours
- **Proportional Content Scaling**: Word limits and content depth scale intelligently with tour length
- **Speaking Rate Optimization**: Calibrated ~150 words per minute for natural, comfortable pacing

---

### 🔊 Natural, Expressive Audio Output

- **GPT-4o Mini TTS Integration**: High-quality speech synthesis with natural tone and pronunciation
- **Personalized Voice Characteristics**: Each agent has tailored instructions for appropriate speech style and tone
- **MP3 Generation**: Direct output to playable MP3 files for flexible consumption

---

## 📋 Project Structure

```
ai_audio_tour_agent/
├── ai_audio_tour_agent.py    # Main Streamlit application (two-tab interface)
├── manager.py                 # TourManager orchestration logic
├── agent.py                   # Specialized agent definitions and configurations
├── locations.py               # Location discovery and Google Places integration
├── printer.py                 # Status update display utilities
├── requirements.txt           # Python package dependencies
└── README.md                  # This file
```

### Core Components

- **ai_audio_tour_agent.py**: Streamlit app with two tabs - "Discover Nearby Sites" and "Generate Tour"
- **manager.py**: `TourManager` class orchestrates research workflow and content generation
- **agent.py**: Defines all specialized agents (History, Architecture, Culture, Culinary, Planner, Orchestrator)
- **locations.py**: Location discovery utilities, nearby places finder, map integration
- **printer.py**: `Printer` class for real-time status updates during tour generation

---

## 🛠️ Installation & Setup

### Prerequisites

- Python 3.8+
- OpenAI API key with access to GPT-4o Mini and TTS models

### Step 1: Clone or Download

```bash
git clone <your-repository-url>
cd ai_audio_tour_agent
```

### Step 2: Create a Virtual Environment (Optional but Recommended)

```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure API Keys

#### Required: OpenAI API Key
- Sign up at [OpenAI Platform](https://platform.openai.com/)
- Get your API key from [API Keys page](https://platform.openai.com/api-keys)
- Enter it in the Streamlit app's sidebar ("🔑 Settings")

#### Optional: Google Maps & Places APIs
- For **full functionality** of the location discovery feature, you can set:
  - `GOOGLE_MAPS_API_KEY`: For interactive map display
  - `GOOGLE_PLACES_API_KEY`: For finding nearby places

**Note**: The app works with **mock demo data** if Google APIs aren't configured, perfect for testing!

### Step 5: Run the Application

```bash
streamlit run ai_audio_tour_agent.py
```

The application will open in your default browser at `http://localhost:8501`.

---

## 📖 Usage

### Quick Start Workflow

**Tab 1: Discover Nearby Sites**
1. Select your interests (History, Architecture, Culinary, Culture)
2. Set search radius (50m - 500m)
3. Enter your location (or use demo coordinates)
4. Click "Find Nearby Sites"
5. Browse the interactive map and select a location from the list

**Tab 2: Generate Tour**
1. **Step 1 - Generate Text**: Click "📝 Generate Text Content" to create the tour text
2. Review the generated tour content
3. **Step 2 - Generate Audio**: Click "🎙️ Generate Audio" to convert text to speech
4. Listen to your tour and download the MP3

### Advanced Features

- **Use Demo Location**: Enable to test with Times Square, NYC coordinates (no API keys needed)
- **Custom Coordinates**: Enter any latitude,longitude pair to explore different locations
- **Map Visualization**: Interactive map shows your location and nearby points of interest
- **Tour Statistics**: View word count, estimated duration, and reading speed

---

## 📦 Dependencies

```
openai                  # OpenAI API client
openai-agents          # Agents SDK and framework
pydantic               # Data validation
pydantic_core          # Core Pydantic functionality
python-dotenv          # Environment variable management
rich                   # Rich terminal formatting
streamlit              # Web application framework
folium                 # Interactive maps
streamlit-folium       # Streamlit integration for Folium
requests               # HTTP library for API calls
```

---

## 🔧 How It Works

### Location Discovery Pipeline

1. **Location Input**: User enters coordinates or uses browser geolocation
2. **Nearby Places Search**: Uses Google Places API (or mock data for demo)
3. **Interest Filtering**: Filters locations by user's selected interests
4. **Map Display**: Shows all nearby sites on an interactive map
5. **Location Selection**: User chooses a specific location for tour generation

### Tour Generation Pipeline (Two-Phase)

**Phase 1: Text Generation**
1. User selects a location and interests
2. Planner Agent analyzes requirements and calculates content allocation
3. Specialist agents (History, Architecture, Culture, Culinary) research the specific location
4. Orchestrator Agent assembles content into a cohesive narrative
5. Final tour text is displayed for review

**Phase 2: Audio Synthesis**
1. User reviews and approves the tour text
2. GPT-4o Mini TTS converts text to natural speech
3. MP3 audio file is generated and available for playback/download

---

## 📁 Project Structure (Updated)

## 🎯 Design Principles

- **Conversational Tone**: All content is written for natural speech, avoiding technical jargon or excessive formatting
- **No Source Citations**: Content flows naturally without interruption for hyperlinks or source attributions
- **Word Limit Compliance**: Strict adherence to calculated word limits ensures proper tour pacing
- **Interest-Driven Focus**: Content emphasis automatically scales with user interest selections
- **Real-Time Information**: Web search ensures tours feature current details, recommendations, and context

---

## 🤝 Contributing

Contributions are welcome! Feel free to open issues, suggest improvements, or submit pull requests.

---

## 📝 License

This project is open source. Please check the repository for license details.

---

## 🙏 Acknowledgments

Built with [OpenAI's Agents SDK](https://platform.openai.com/) and powered by GPT-4o Mini for intelligent, context-aware content generation.

---

**Enjoy your AI-guided audio tours! 🎧✨**

