# 🎧 AI Audio Tour Agent

A conversational voice agent system that generates immersive, self-guided audio tours based on user location, areas of interest, and preferred tour duration. Built on OpenAI's Agents SDK with real-time web search integration and expressive text-to-speech for natural, engaging audio content.

---

## 🌟 Overview

The AI Audio Tour Agent orchestrates a sophisticated multi-agent system to deliver personalized, location-specific audio tours. Each specialized agent contributes unique expertise—from historical narratives to architectural insights, cultural exploration, and culinary recommendations—creating a comprehensive, engaging experience tailored to user preferences.

---

## 🚀 Key Features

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

- **Dynamic Location-Based Generation**: Content automatically adapts to user-specified locations
- **Real-Time Web Search**: Integrated web search ensures current, relevant, and accurate information
- **Interest Filtering**: Customizable interest categories allow users to shape tour focus and emphasis
- **Weighted Allocation**: Content time allocations dynamically adjust based on interest preferences

---

### ⏱️ Flexible Tour Duration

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
├── ai_audio_tour_agent.py    # Main Streamlit application interface
├── manager.py                 # TourManager orchestration logic
├── agent.py                   # Specialized agent definitions and configurations
├── printer.py                 # Status update display utilities
├── requirements.txt           # Python package dependencies
└── README.md                  # This file
```

### Core Components

- **ai_audio_tour_agent.py**: Streamlit-based web interface for user input and audio playback
- **manager.py**: `TourManager` class orchestrates research workflow and content generation
- **agent.py**: Defines all specialized agents (History, Architecture, Culture, Culinary, Planner, Orchestrator)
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

### Step 4: Configure API Key

#### Option A: Environment Variable
Create a `.env` file in the project root:
```
OPENAI_API_KEY=your_api_key_here
```

#### Option B: Streamlit Interface
Launch the app and enter your API key in the sidebar settings.

### Step 5: Run the Application

```bash
streamlit run ai_audio_tour_agent.py
```

The application will open in your default browser at `http://localhost:8501`.

---

## 📖 Usage

1. **Enter Location**: Specify the location you'd like to explore (e.g., "Paris, France" or "New York City")
2. **Select Interests**: Choose which aspects interest you most (History, Architecture, Culture, Culinary)
3. **Choose Duration**: Select your preferred tour length (15, 30, or 60 minutes)
4. **Generate Tour**: Click the generate button and wait for the system to create personalized content
5. **Listen & Enjoy**: Play the generated MP3 file directly in the interface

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
```

---

## 🔧 How It Works

### Tour Generation Pipeline

1. **Planning Phase**: The Planner Agent analyzes user inputs and calculates optimal word limits for each agent
2. **Research Phase**: All specialized agents conduct concurrent web searches to gather current, relevant information
3. **Content Generation**: Agents generate conversational content within calculated word limits, styled for audio narration
4. **Assembly Phase**: The Orchestrator Agent assembles individual sections into a cohesive narrative flow
5. **Audio Synthesis**: The complete tour text is converted to natural-sounding speech using GPT-4o Mini TTS

---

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

