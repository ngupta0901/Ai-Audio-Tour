# Quick Start Guide - AI Audio Tour Agent v2.0

## Installation (Updated for v2.0)

```bash
# 1. Clone/navigate to project
cd ai_audio_tour_agent

# 2. Create virtual environment
python -m venv .venv
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 3. Install updated dependencies
pip install -r requirements.txt

# 4. Run the app
streamlit run ai_audio_tour_agent.py
```

## Using the New Location-Based Features

### Option 1: Demo Mode (No API Keys Needed)

Perfect for testing!

1. Open the app in browser (default: `http://localhost:8501`)
2. Go to **"Discover Nearby Sites"** tab
3. Check "Use Demo Location" ✅
4. Select interests (History, Architecture, Culinary, Culture)
5. Click "🔍 Find Nearby Sites"
6. You'll see 6-8 mock locations around Times Square, NYC
7. Click on a location checkbox to select it
8. Go to **"Generate Tour"** tab
9. Click "📝 Generate Text Content"
10. Review the generated tour text
11. Click "🎙️ Generate Audio"
12. Listen and download! 🎧

### Option 2: Real Locations (With Google APIs)

1. Get Google Places API key: https://developers.google.com/maps/documentation/places
2. Get Google Maps API key: https://developers.google.com/maps
3. Enter your location coordinates or address
4. Click "🔍 Find Nearby Sites"
5. Follow the same workflow as Demo Mode

### Option 3: Manual Location

1. Enter latitude,longitude (e.g., `48.8584,2.2945` for Eiffel Tower)
2. Select interests
3. Click "🔍 Find Nearby Sites"
4. Continue with tour generation

## New Two-Phase Workflow

### Phase 1: Generate Text
- Located in "Generate Tour" tab
- Click "📝 Generate Text Content"
- Wait for AI agents to research your location
- Review the complete tour text
- See word count and estimated duration

### Phase 2: Generate Audio
- After reviewing text, click "🎙️ Generate Audio"
- Your tour is converted to natural-sounding speech
- Download MP3 or listen in browser
- Share the audio file!

## Features Overview

### 📍 Tab 1: Discover Nearby Sites

**What You Can Do**:
- Filter locations by interest categories
- Set custom search radius (50m - 500m)
- View interactive map of your location
- See distance, rating, and category for each site
- Select any nearby location for tour generation

**Settings**:
- 📍 Search Radius: 50-500 meters
- 🎯 Interests: History, Architecture, Culinary, Culture
- 📌 Location: Coordinates or demo location

### 🎧 Tab 2: Generate Tour

**Step 1: Text Generation**
- Generates written tour content
- Location-specific details and navigation hints
- Natural conversational style
- Appropriate length for your desired duration

**Step 2: Audio Generation**
- Converts text to speech
- High-quality voice using GPT-4o Mini TTS
- Download as MP3
- Stream directly in browser

## Settings (Sidebar)

### Required
- **OpenAI API Key**: Needed for LLM and TTS
  - Get from: https://platform.openai.com/api-keys

### Optional
- **Google Maps API Key**: Enhanced map features
- **Google Places API Key**: Real location search

*Note: App works with demo data without Google APIs!*

## Example Workflow

```
1. Open app
2. Enable "Use Demo Location" ✓
3. Select: [History] [Architecture] ✓
4. Set radius: 200m
5. Click "Find Nearby Sites"
   → See 8 locations on map
6. Click checkbox for "Art Deco Building"
7. Switch to "Generate Tour" tab
8. Set duration: 15 minutes
9. Click "Generate Text Content"
   → 2-3 min wait for AI research
   → Review 2000-2500 word tour
10. Click "Generate Audio"
    → 1-2 min for TTS processing
    → Download or listen!
11. Share or save the MP3 file
```

## Tips & Tricks

### Demo Location
- Times Square, NYC: `40.7580, -73.9855`
- Provides 8 realistic mock locations
- Perfect for UI testing

### Custom Coordinates
- Eiffel Tower: `48.8584, 2.2945`
- Statue of Liberty: `40.6892, -74.0445`
- Big Ben: `51.4975, -0.1357`

### Best Tour Durations
- Quick Tour: 5-10 minutes
- Standard: 15 minutes
- Detailed: 30 minutes
- Extended: 45-60 minutes

### API Cost Tips
- Text generation: ~$0.001-0.005 per tour
- Audio generation: ~$0.015-0.04 per tour (depends on length)
- Demo mode: FREE (uses mock data)

## Troubleshooting

### "Find Nearby Sites" returns no results
- Try increasing search radius
- Use demo location instead
- Check internet connection

### Audio generation fails
- Verify OpenAI API key is correct
- Check account has TTS credits
- Try generating text again first

### Map not showing
- Install folium: `pip install folium streamlit-folium`
- Restart streamlit app
- Use demo location for mock data

### Tour text doesn't mention my location
- Regenerate text - AI agents research real locations
- Verify location was properly selected
- Check interests match location type

## Questions?

For issues or feature requests, check the README.md or UPDATES_V2.md files for more details!

Happy exploring! 🎧🌍
